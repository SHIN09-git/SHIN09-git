#!/usr/bin/env python3
"""Build catalog.json, docs/MATERIALS_BRANCH_MAP.md, and auto-managed sections of README.md.

Uses Python 3.10+ standard library only.
Modes:
  --offline : rebuild deterministically from data/seed_catalog.json and data/branches_snapshot.json
  --live    : query GitHub API (via GITHUB_TOKEN or `gh api`) to discover new repos, STUDY.yml files,
              L2-hub subdirectories, releases, topics, and research/* branches.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRIPT_DIR.parent
sys.path.insert(0, str(SCRIPT_DIR))

from validate_study import parse_study_yaml, validate_study_dict  # noqa: E402

VERIFICATION_LABELS = {
    "lean4": "Lean 4",
    "interval-certificate": "区间证书",
    "integer-certificate": "整数证书",
    "python-exact": "精确复算",
    "empirical-audit": "数据审计",
    "simulation": "数值模拟",
}

SUBFIELD_LABELS = {
    "micro-transport": "微结构—输运极限",
    "crystallography": "晶体相图与滑移力学",
    "materials-informatics": "材料信息学审计",
    "electrochemistry": "电化学与能源材料",
    "porous-stokes-knudsen": "多孔介质 / Stokes / Knudsen",
    "mechanics-metamaterials": "力学超材料与断裂",
    "thermal-defects": "热输运 / 晶界 / 扩散",
    "condensed-matter": "凝聚态多体",
    "statistical-physics": "统计物理与无序输运",
    "number-theory": "解析数论",
    "probability": "概率论",
    "relativity-gravity": "引力与相对论",
    "algorithms": "算法复杂度",
    "ai-runtime": "AI 运行时与评测",
    "writing-tools": "写作与文档工作台",
    "games": "游戏开发",
    "media-apps": "创意应用",
}

BRANCH_BUCKET_ORDER = [
    ("porous-stokes-knudsen", "多孔介质、Stokes 渗透率、TPMS 与 Knudsen 气体输运"),
    ("diffusion-microstructure-inverse", "扩散、晶界、Arrhenius、微结构 CT 与深度反演"),
    ("mechanics-metamaterials-fracture", "力学超材料（拉胀/五模）、断裂、压痕与粘弹性"),
    ("electrochemistry-batteries", "电池、电化学阻抗（MIEC/PITT/DVA/DRT）与隔膜/电解液"),
    ("thermal-phonon-thermoelectric", "热输运、声子平均自由程、热电与谱反演"),
    ("other-materials", "其他材料研究分支"),
]


def classify_materials_branch(branch_name: str) -> str:
    """Classify a materials research/* branch name into a canonical subfield bucket."""
    n = branch_name.lower()
    if any(
        k in n
        for k in (
            "stokes",
            "tpms",
            "gyroid",
            "schwarz",
            "scaffold",
            "knudsen",
            "brinkman",
            "nmr-pore",
            "short-bridge",
            "wall-slip",
            "surface-membrane",
        )
    ):
        return "porous-stokes-knudsen"
    if any(
        k in n
        for k in (
            "separator",
            "chemoelastic",
            "cycling-pressure",
            "dva-",
            "electrode-rail",
            "electrolyte",
            "miec-",
            "pitt-",
            "microkinetic",
            "drt-",
        )
    ):
        return "electrochemistry-batteries"
    if any(
        k in n
        for k in (
            "auxetic",
            "both-conductivities-bulk-shear",
            "conductivity-matched-elastic-shear",
            "cohesive",
            "eigenstrain",
            "fiber-avalanche",
            "flexoelectric",
            "fracture",
            "indentation",
            "pentamode",
            "pinned-crack",
            "viscoelastic",
            "interface-stable",
        )
    ):
        return "mechanics-metamaterials-fracture"
    if any(k in n for k in ("thermal", "thermoelectric", "phonon-mfp", "electrothermal", "matsubara")):
        return "thermal-phonon-thermoelectric"
    if any(
        k in n
        for k in (
            "arrhenius",
            "darken",
            "diffusion",
            "grain-boundary",
            "spinodal",
            "texture-diffraction",
            "winterbottom",
            "hall-",
            "robin-relaxation",
            "ct-transport",
            "voxel-contact",
            "stratified",
            "surface-admittance",
            "contact-free-onset",
            "layered-contact",
            "graded-removal",
        )
    ):
        return "diffusion-microstructure-inverse"
    return "other-materials"


class GitHubClient:
    """Minimal GitHub REST/GraphQL client using GITHUB_TOKEN or local `gh api`."""

    def __init__(self) -> None:
        self.token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
        self.use_gh = not bool(self.token)

    def get_json(self, endpoint: str) -> Any:
        endpoint = endpoint.lstrip("/")
        if self.use_gh:
            proc = subprocess.run(
                ["gh", "api", endpoint],
                capture_output=True,
                text=True,
                check=False,
            )
            if proc.returncode != 0:
                if "404" in proc.stderr or "Not Found" in proc.stderr:
                    return None
                raise RuntimeError(f"gh api {endpoint} failed: {proc.stderr.strip()}")
            return json.loads(proc.stdout)

        url = f"https://api.github.com/{endpoint}"
        req = urllib.request.Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {self.token}",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "SHIN09-git-catalog-builder",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            if err.code == 404:
                return None
            raise RuntimeError(f"GitHub API {endpoint} returned HTTP {err.code}: {err.read().decode('utf-8', 'ignore')}") from err

    def get_paginated(self, endpoint: str) -> list[Any]:
        results: list[Any] = []
        sep = "&" if "?" in endpoint else "?"
        page = 1
        while True:
            batch = self.get_json(f"{endpoint}{sep}per_page=100&page={page}")
            if not batch:
                break
            if not isinstance(batch, list):
                break
            results.extend(batch)
            if len(batch) < 100:
                break
            page += 1
        return results

    def post_graphql(self, query: str, variables: dict[str, Any] | None = None) -> dict[str, Any]:
        payload_obj: dict[str, Any] = {"query": query}
        if variables:
            payload_obj["variables"] = variables
        if self.use_gh:
            cmd = ["gh", "api", "graphql", "-f", f"query={query}"]
            for k, v in (variables or {}).items():
                if v is not None:
                    cmd.extend(["-f", f"{k}={v}"])
            proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
            if proc.returncode != 0:
                raise RuntimeError(f"gh api graphql failed: {proc.stderr.strip()}")
            return json.loads(proc.stdout)

        body = json.dumps(payload_obj).encode("utf-8")
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=body,
            method="POST",
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {self.token}",
                "Content-Type": "application/json",
                "User-Agent": "SHIN09-git-catalog-builder",
            },
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def fetch_study_file(self, owner: str, repo: str, path_prefix: str = "", ref: str | None = None) -> dict[str, Any] | None:
        ref_q = f"?ref={urllib.parse.quote(ref, safe='')}" if ref else ""
        for fname in ("STUDY.yml", "STUDY.yaml", "STUDY.json"):
            full_path = f"{path_prefix.rstrip('/')}/{fname}" if path_prefix else fname
            payload = self.get_json(f"repos/{owner}/{repo}/contents/{urllib.parse.quote(full_path, safe='/')}{ref_q}")
            if isinstance(payload, dict) and payload.get("content"):
                raw_text = base64.b64decode(payload["content"]).decode("utf-8")
                parsed = json.loads(raw_text) if fname.endswith(".json") else parse_study_yaml(raw_text)
                errs = validate_study_dict(parsed, source=f"{repo}/{full_path}")
                if errs:
                    print(f"WARN: invalid study metadata in {repo}/{full_path}: {'; '.join(errs)}", file=sys.stderr)
                    return None
                return parsed
        return None


def fetch_live_state(seed: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    """Query GitHub for all public non-fork repos, STUDY.yml files, L2 studies, and research branches."""
    owner = seed["owner"]
    excluded = set(seed.get("excluded_repos", []))
    client = GitHubClient()

    live_repos_raw = client.get_paginated(f"users/{owner}/repos?type=owner&sort=pushed")
    seed_by_repo = {item["repo"]: dict(item) for item in seed["repositories"]}

    merged_repos: list[dict[str, Any]] = []
    l2_studies: list[dict[str, Any]] = []

    for raw in live_repos_raw:
        name = raw["name"]
        if raw.get("fork") or raw.get("private") or name in excluded:
            continue

        default_branch = raw.get("default_branch") or "main"
        base_entry = seed_by_repo.get(name, {})
        remote_study = client.fetch_study_file(owner, name, ref=default_branch)

        releases = client.get_json(f"repos/{owner}/{name}/releases?per_page=5") or []
        latest_release = releases[0]["tag_name"] if isinstance(releases, list) and releases else None

        entry: dict[str, Any] = dict(base_entry)
        if remote_study:
            entry.update(remote_study)
            entry["metadata_source"] = "STUDY.yml"
        elif base_entry:
            entry["metadata_source"] = "seed_catalog"
        else:
            entry = {
                "repo": name,
                "id": f"auto-{name.lower()}",
                "title_zh": name,
                "title_en": name,
                "domain": "unclassified",
                "subfield": "unclassified",
                "level": "L1",
                "status": "active",
                "date": (raw.get("created_at") or "")[:10],
                "updated": (raw.get("pushed_at") or "")[:10],
                "priority": 999,
                "promoted": False,
                "verification": [],
                "entry": "README.md",
                "summary_zh": raw.get("description") or "（尚未添加 STUDY.yml 或仓库描述）",
                "metadata_source": "github-discovery",
            }

        entry["repo"] = name
        entry["url"] = raw.get("html_url") or f"https://github.com/{owner}/{name}"
        entry["default_branch"] = default_branch
        entry["pushed_at"] = (raw.get("pushed_at") or "")[:10]
        entry["created_at"] = (raw.get("created_at") or "")[:10]
        entry["topics"] = sorted(raw.get("topics") or [])
        entry["latest_release"] = latest_release
        entry["stars"] = raw.get("stargazers_count", 0)
        entry.setdefault("updated", entry["pushed_at"] or entry.get("date", ""))
        entry.setdefault("priority", 500)
        entry.setdefault("promoted", False)
        entry.setdefault("verification", [])
        entry.setdefault("entry", "README.md")
        merged_repos.append(entry)

        # If this repository is an L2-hub, prefer single-file catalog_file (scales to 1000+ studies in 1-2 API calls)
        if entry.get("level") == "L2-hub":
            catalog_file = entry.get("catalog_file")
            if isinstance(catalog_file, str) and catalog_file.strip():
                cf_path = catalog_file.strip("/")
                ref_q = f"?ref={urllib.parse.quote(default_branch, safe='')}"
                cf_payload = client.get_json(f"repos/{owner}/{name}/contents/{urllib.parse.quote(cf_path, safe='/')}{ref_q}")
                hub_json: dict[str, Any] | None = None
                if isinstance(cf_payload, dict):
                    if cf_payload.get("content"):
                        hub_json = json.loads(base64.b64decode(cf_payload["content"]).decode("utf-8"))
                    elif cf_payload.get("sha"):
                        blob = client.get_json(f"repos/{owner}/{name}/git/blobs/{cf_payload['sha']}")
                        if isinstance(blob, dict) and blob.get("content"):
                            hub_json = json.loads(base64.b64decode(blob["content"]).decode("utf-8"))
                if isinstance(hub_json, dict):
                    counts = hub_json.get("counts") or {}
                    studies_list = hub_json.get("studies") or []
                    entry["hub_study_count"] = int(counts.get("total_studies", len(studies_list)))
                    entry["hub_subfields"] = hub_json.get("subfields") or []
                    for s in studies_list:
                        if s.get("promoted"):
                            sub_path = (s.get("path") or f"studies/{s.get('slug', '')}").strip("/")
                            l2_studies.append(
                                {
                                    "id": s.get("id") or f"{name}-{s.get('slug', '')}",
                                    "title_zh": s.get("title") or s.get("slug", ""),
                                    "subfield": s.get("subfield", ""),
                                    "summary_zh": s.get("summary_zh") or s.get("title", ""),
                                    "verification": s.get("artifacts", []),
                                    "date": s.get("date", ""),
                                    "repo": name,
                                    "subpath": sub_path,
                                    "url": f"https://github.com/{owner}/{name}/tree/{default_branch}/{sub_path}",
                                }
                            )
            else:
                studies_dirs = [d.strip("/") for d in entry.get("studies_dirs", ["studies"])]
                tree = client.get_json(f"repos/{owner}/{name}/git/trees/{default_branch}?recursive=1")
                if isinstance(tree, dict) and isinstance(tree.get("tree"), list):
                    for node in tree["tree"]:
                        path = node.get("path", "")
                        if node.get("type") != "blob":
                            continue
                        fname = Path(path).name
                        if fname not in {"STUDY.yml", "STUDY.yaml", "STUDY.json"}:
                            continue
                        parent = str(Path(path).parent)
                        if parent == ".":
                            continue
                        if not any(parent == d or parent.startswith(d + "/") for d in studies_dirs):
                            continue
                        sub_study = client.fetch_study_file(owner, name, path_prefix=parent, ref=default_branch)
                        if sub_study:
                            sub_study["repo"] = name
                            sub_study["subpath"] = parent
                            sub_study["url"] = f"https://github.com/{owner}/{name}/tree/{default_branch}/{parent}"
                            l2_studies.append(sub_study)

    # Fetch tracked research/* branches via paginated GraphQL (1 call per 100 branches)
    branch_query = """
    query($owner: String!, $name: String!, $cursor: String) {
      repository(owner: $owner, name: $name) {
        refs(refPrefix: "refs/heads/", first: 100, after: $cursor) {
          pageInfo { hasNextPage endCursor }
          nodes {
            name
            target { ... on Commit { oid committedDate messageHeadline } }
          }
        }
      }
    }
    """
    tracked = seed.get("tracked_branch_repos", [])
    branches_snapshot: dict[str, Any] = {"owner": owner, "repos": {}}
    for repo_name in tracked:
        nodes: list[dict[str, Any]] = []
        cursor: str | None = None
        while True:
            gdata = client.post_graphql(branch_query, {"owner": owner, "name": repo_name, "cursor": cursor})
            repo_data = (gdata.get("data") or {}).get("repository")
            if not repo_data:
                break
            refs = repo_data["refs"]
            nodes.extend(refs.get("nodes") or [])
            page_info = refs.get("pageInfo") or {}
            if not page_info.get("hasNextPage"):
                break
            cursor = page_info.get("endCursor")

        research_branches = []
        for node in nodes:
            bname = node["name"]
            if not bname.startswith("research/"):
                continue
            target = node.get("target") or {}
            research_branches.append(
                {
                    "name": bname,
                    "sha": (target.get("oid") or "")[:7],
                    "date": (target.get("committedDate") or "")[:10],
                    "headline": target.get("messageHeadline") or "",
                    "bucket": (
                        classify_materials_branch(bname)
                        if repo_name in {"microstructure-transport-limits", "pem-load-transfer-audit"}
                        else "repo-extension"
                    ),
                    "url": f"https://github.com/{owner}/{repo_name}/tree/{urllib.parse.quote(bname, safe='/')}",
                }
            )
        research_branches.sort(key=lambda x: (x["date"], x["name"]), reverse=True)
        branches_snapshot["repos"][repo_name] = research_branches

    l2_studies.sort(key=lambda x: (x.get("date", ""), x.get("id", "")), reverse=True)
    return merged_repos, l2_studies, branches_snapshot


def load_offline_state(seed: dict[str, Any], snapshot_path: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    owner = seed["owner"]
    repos: list[dict[str, Any]] = []
    for item in seed["repositories"]:
        entry = dict(item)
        entry["url"] = f"https://github.com/{owner}/{entry['repo']}"
        entry.setdefault("default_branch", "main")
        entry.setdefault("topics", [])
        entry.setdefault("latest_release", None)
        entry.setdefault("metadata_source", "seed_catalog")
        repos.append(entry)
    if snapshot_path.exists():
        branches_snapshot = json.loads(snapshot_path.read_text(encoding="utf-8"))
    else:
        branches_snapshot = {"owner": owner, "repos": {}}
    return repos, [], branches_snapshot


def _verif_badges(tags: list[str]) -> str:
    if not tags:
        return "—"
    return " · ".join(VERIFICATION_LABELS.get(t, t) for t in tags)


def _entry_link(repo_entry: dict[str, Any]) -> str:
    url = repo_entry["url"]
    entry = repo_entry.get("entry") or "README.md"
    if entry and entry != "README.md":
        branch = repo_entry.get("default_branch") or "main"
        return f"{url}/blob/{branch}/{entry}"
    return url


def _release_badge(repo_entry: dict[str, Any]) -> str:
    rel = repo_entry.get("latest_release")
    return f"`{rel}`" if rel else "—"


def render_featured_section(repos: list[dict[str, Any]]) -> str:
    featured = [r for r in repos if r.get("promoted")]
    featured.sort(key=lambda r: (r.get("priority", 500), r.get("repo", "")))
    lines = [
        "| 领域 | 代表成果 | 验证方式 | 提交 / 更新 |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for r in featured:
        sub = SUBFIELD_LABELS.get(r.get("subfield", ""), r.get("subfield", ""))
        link = f"[{r['title_zh']}]({_entry_link(r)})"
        repo_tag = f"[`{r['repo']}`]({r['url']})"
        verif = _verif_badges(r.get("verification", []))
        date_str = r.get("date", "")
        if r.get("updated") and r["updated"] != date_str:
            date_str = f"{date_str}（更新 {r['updated']}）"
        lines.append(f"| {sub} | **{link}**<br>{repo_tag} — {r['summary_zh']} | {verif} | {date_str} |")
    return "\n".join(lines)


def render_domain_table(repos: list[dict[str, Any]], domain: str, include_verif: bool = True) -> str:
    subset = [r for r in repos if r.get("domain") == domain]
    subset.sort(key=lambda r: (r.get("priority", 500), r.get("date", ""), r.get("repo", "")))
    if include_verif:
        lines = [
            "| 仓库与成果 | 子方向 | 核心内容 | 验证与版本 | 日期 |",
            "| :--- | :--- | :--- | :--- | :--- |",
        ]
        for r in subset:
            sub = SUBFIELD_LABELS.get(r.get("subfield", ""), r.get("subfield", ""))
            verif = _verif_badges(r.get("verification", []))
            rel = _release_badge(r)
            vr = verif if rel == "—" else f"{verif} · {rel}"
            lines.append(
                f"| [**{r['repo']}**]({r['url']})<br>{r['title_zh']} | {sub} | {r['summary_zh']} | {vr} | {r.get('date', '')} |"
            )
    else:
        lines = [
            "| 仓库 | 类型 | 简介 | 版本 | 最近更新 |",
            "| :--- | :--- | :--- | :--- | :--- |",
        ]
        for r in subset:
            sub = SUBFIELD_LABELS.get(r.get("subfield", ""), r.get("subfield", ""))
            lines.append(
                f"| [**{r['repo']}**]({r['url']}) | {sub} | {r['summary_zh']} | {_release_badge(r)} | {r.get('updated', r.get('date', ''))} |"
            )
    return "\n".join(lines)


def render_unclassified_section(repos: list[dict[str, Any]], l2_studies: list[dict[str, Any]]) -> str:
    parts: list[str] = []
    builtin = {"materials-science", "math-physics", "software", "unclassified"}
    extra_domains = sorted({r.get("domain", "") for r in repos if r.get("domain") and r.get("domain") not in builtin})
    for dom in extra_domains:
        parts.append(f"\n---\n\n## 其他方向 · `{dom}`\n")
        parts.append(render_domain_table(repos, dom, include_verif=True))
    if l2_studies:
        parts.append("\n### 专题合集仓子研究（自动发现）\n")
        parts.append("| 成果 | 所属合集仓 | 子方向 | 验证 | 日期 |")
        parts.append("| :--- | :--- | :--- | :--- | :--- |")
        for s in l2_studies:
            sub = SUBFIELD_LABELS.get(s.get("subfield", ""), s.get("subfield", ""))
            parts.append(
                f"| [{s['title_zh']}]({s['url']}) — {s['summary_zh']} | `{s['repo']}` | {sub} | {_verif_badges(s.get('verification', []))} | {s.get('date', '')} |"
            )
    unclassified = [r for r in repos if r.get("domain") == "unclassified"]
    if unclassified:
        parts.append("\n### 新发现待归类仓库（可补充 `STUDY.yml`）\n")
        for r in unclassified:
            parts.append(f"- [**{r['repo']}**]({r['url']})（{r.get('date', '')}）：{r['summary_zh']}")
    return "\n".join(parts).strip() if parts else "<!-- no extra domains, unclassified repos, or external L2 studies yet -->"


def render_branch_map(branches_snapshot: dict[str, Any]) -> str:
    owner = branches_snapshot.get("owner", "SHIN09-git")
    repos_map: dict[str, list[dict[str, Any]]] = branches_snapshot.get("repos", {})
    mtl_branches = repos_map.get("microstructure-transport-limits", [])
    total_all = sum(len(v) for v in repos_map.values())

    lines: list[str] = [
        "# 材料学延伸研究分支总地图（自动索引）",
        "",
        f"本页由 [`scripts/build_catalog.py`](../scripts/build_catalog.py) 自动生成，集中索引各材料学及交叉研究仓库中尚未合入 `main` 的 **{total_all} 条 `research/*` 专题分支**，避免新成果“隐身”在分支列表中。",
        "",
        "> **说明**：各分支均对应独立问题、假设与复现脚本，不代表已合入对应仓库 `main` 冻结预印本。拟对外宣传或长期维护的专题，建议按 [三层归档制度](STUDY_SCHEMA.md) 迁入 L2 专题合集仓 `main` 或升级为 L1 独立仓。",
        "",
        "## 一、总览统计",
        "",
        "| 仓库 | `research/*` 分支数 | 主线主题 |",
        "| :--- | :---: | :--- |",
    ]
    repo_notes = {
        "microstructure-transport-limits": "多物理场微结构表征与反演可辨识性集群（多孔/电化学/力学/热/扩散）",
        "lj-two-site-phase-diagram": "二维三角晶格声子稳定性（Lean 证书）与六势阱壁度量",
        "square-lattice-seven-site-bound": "导电率前沿上游源分支（已汇总至 microstructure-transport-limits）与次半窗口",
        "pem-load-transfer-audit": "电化学阻抗谱弛豫时间分布（DRT）双频带可辨识性认证",
        "hubbard-pair-correlated-disorder": "高阶微扰与周期超晶格有限原子读出 Lean 形式化",
    }
    for rname, blist in repos_map.items():
        if not blist:
            continue
        lines.append(
            f"| [`{rname}`](https://github.com/{owner}/{rname}/branches/all) | **{len(blist)}** | {repo_notes.get(rname, '延伸研究分支')} |"
        )

    # Section 2: MTL 93 branches grouped by subfield
    if mtl_branches:
        lines.extend(
            [
                "",
                f"## 二、`microstructure-transport-limits` 多物理场专题分支（共 {len(mtl_branches)} 条）",
                "",
            ]
        )
        by_bucket: dict[str, list[dict[str, Any]]] = {}
        for b in mtl_branches:
            bucket = b.get("bucket") or classify_materials_branch(b["name"])
            by_bucket.setdefault(bucket, []).append(b)

        for bucket_key, bucket_title in BRANCH_BUCKET_ORDER:
            items = by_bucket.get(bucket_key, [])
            if not items:
                continue
            items_sorted = sorted(items, key=lambda x: (x.get("date", ""), x["name"]), reverse=True)
            lines.append(f"### {bucket_title}（{len(items_sorted)}）")
            lines.append("")
            lines.append("| 分支 | 提交日期 | 核心成果摘要 |")
            lines.append("| :--- | :--- | :--- |")
            for item in items_sorted:
                short_name = item["name"].removeprefix("research/")
                headline = item.get("headline", "").replace("|", "\\|")
                lines.append(f"| [`{short_name}`]({item['url']}) | {item.get('date', '')} | {headline} |")
            lines.append("")

    # Section 3: Other repos' research branches
    other_repos = [(r, bl) for r, bl in repos_map.items() if r != "microstructure-transport-limits" and bl]
    if other_repos:
        lines.append("## 三、其他研究仓库的延伸分支")
        lines.append("")
        lines.append("| 仓库 | 分支 | 提交日期 | 核心成果摘要 |")
        lines.append("| :--- | :--- | :--- | :--- |")
        for rname, blist in other_repos:
            for item in sorted(blist, key=lambda x: (x.get("date", ""), x["name"]), reverse=True):
                short_name = item["name"].removeprefix("research/")
                headline = item.get("headline", "").replace("|", "\\|")
                lines.append(f"| [`{rname}`](https://github.com/{owner}/{rname}) | [`{short_name}`]({item['url']}) | {item.get('date', '')} | {headline} |")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def replace_marker(text: str, name: str, replacement: str) -> str:
    start_tag = f"<!-- AUTO-{name}:START -->"
    end_tag = f"<!-- AUTO-{name}:END -->"
    pattern = re.compile(rf"({re.escape(start_tag)})(.*?)({re.escape(end_tag)})", re.DOTALL)
    if not pattern.search(text):
        raise ValueError(f"Missing marker pair {start_tag} ... {end_tag} in README.md")
    return pattern.sub(rf"\1\n{replacement}\n\3", text, count=1)


def render_stats_line(repos: list[dict[str, Any]], l2_studies: list[dict[str, Any]], branches_snapshot: dict[str, Any]) -> str:
    owner = branches_snapshot.get("owner", "SHIN09-git")
    mat_count = sum(1 for r in repos if r.get("domain") == "materials-science")
    mp_count = sum(1 for r in repos if r.get("domain") == "math-physics")
    sw_count = sum(1 for r in repos if r.get("domain") == "software")
    other_count = sum(
        1 for r in repos if r.get("domain") not in {"materials-science", "math-physics", "software", "unclassified"}
    )
    hub_study_total = sum(int(r.get("hub_study_count", 0)) for r in repos)
    total_l2 = hub_study_total if hub_study_total > 0 else len(l2_studies)
    total_branches = sum(len(v) for v in branches_snapshot.get("repos", {}).values())
    other_part = f" · 其他新方向 **{other_count}** 个" if other_count else ""
    extra = f" · L2 专题子研究 **{total_l2}** 项" if total_l2 else ""
    map_url = f"https://github.com/{owner}/{owner}/blob/main/docs/MATERIALS_BRANCH_MAP.md"
    return (
        f"> 当前自动收录：材料学 **{mat_count}** 个 · 数学与物理 **{mp_count}** 个 · "
        f"软件与 AI 工具 **{sw_count}** 个{other_part}{extra} · [源研究分支 **{total_branches}** 条]({map_url})"
    )


def build_all(mode: str, root: Path = ROOT_DIR) -> dict[str, Any]:
    seed_path = root / "data" / "seed_catalog.json"
    snapshot_path = root / "data" / "branches_snapshot.json"
    readme_path = root / "README.md"
    branch_map_path = root / "docs" / "MATERIALS_BRANCH_MAP.md"
    catalog_path = root / "catalog.json"

    seed = json.loads(seed_path.read_text(encoding="utf-8"))
    if mode == "live":
        repos, l2_studies, branches_snapshot = fetch_live_state(seed)
        snapshot_path.write_text(json.dumps(branches_snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    else:
        repos, l2_studies, branches_snapshot = load_offline_state(seed, snapshot_path)

    repos.sort(key=lambda r: (r.get("priority", 500), r.get("repo", "")))
    hub_study_total = sum(int(r.get("hub_study_count", 0)) for r in repos)

    catalog = {
        "schema_version": seed.get("schema_version", "1.0"),
        "owner": seed["owner"],
        "mode": mode,
        "counts": {
            "total_original_repos": len(repos),
            "materials_science": sum(1 for r in repos if r.get("domain") == "materials-science"),
            "math_physics": sum(1 for r in repos if r.get("domain") == "math-physics"),
            "software": sum(1 for r in repos if r.get("domain") == "software"),
            "other_domains": sum(
                1 for r in repos if r.get("domain") not in {"materials-science", "math-physics", "software", "unclassified"}
            ),
            "l2_hub_studies": hub_study_total,
            "promoted_l2_studies": len(l2_studies),
            "tracked_research_branches": sum(len(v) for v in branches_snapshot.get("repos", {}).values()),
        },
        "repositories": repos,
        "l2_studies": l2_studies,
        "research_branches": branches_snapshot.get("repos", {}),
    }
    catalog_path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    branch_map_md = render_branch_map(branches_snapshot)
    branch_map_path.write_text(branch_map_md, encoding="utf-8")

    readme = readme_path.read_text(encoding="utf-8")
    readme = replace_marker(readme, "STATS", render_stats_line(repos, l2_studies, branches_snapshot))
    readme = replace_marker(readme, "FEATURED", render_featured_section(repos))
    readme = replace_marker(readme, "MATERIALS-TABLE", render_domain_table(repos, "materials-science", include_verif=True))
    readme = replace_marker(readme, "MATH-PHYSICS-TABLE", render_domain_table(repos, "math-physics", include_verif=True))
    readme = replace_marker(readme, "SOFTWARE-TABLE", render_domain_table(repos, "software", include_verif=False))
    readme = replace_marker(readme, "UNCLASSIFIED", render_unclassified_section(repos, l2_studies))
    readme_path.write_text(readme, encoding="utf-8")
    return catalog


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Build SHIN09-git research catalog and profile README.")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--live", action="store_true", help="Query live GitHub API for repos, STUDY.yml, and branches.")
    group.add_argument("--offline", action="store_true", help="Rebuild deterministically from local data/ snapshots.")
    args = parser.parse_args(argv[1:])

    mode = "live" if args.live else "offline"
    catalog = build_all(mode=mode)
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    print(f"[{ts}] Rebuilt catalog ({mode}): {json.dumps(catalog['counts'], ensure_ascii=False)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
