#!/usr/bin/env python3
"""Build catalog.json, branch maps, and auto-managed sections of README.md.

Uses Python 3.10+ standard library only.
Modes:
  --live    : query GitHub API (via GITHUB_TOKEN or `gh api`) across all public non-fork repos,
              persist data/live_repos_snapshot.json & data/branches_snapshot.json, and rebuild outputs.
  --offline : rebuild deterministically from data/live_repos_snapshot.json & data/branches_snapshot.json
              (matching --live output). If live_repos_snapshot.json is missing, writes safely to
              --output-dir (default: preview/) instead of overwriting the production homepage.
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

DOMAIN_LABELS = {
    "materials-science": "材料科学",
    "math-physics": "数学与理论物理",
    "software": "软件与 AI 工具",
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
            proc = subprocess.run(["gh", "api", endpoint], capture_output=True, text=True, check=False)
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
            raise RuntimeError(
                f"GitHub API {endpoint} returned HTTP {err.code}: {err.read().decode('utf-8', 'ignore')}"
            ) from err

    def get_paginated(self, endpoint: str) -> list[Any]:
        results: list[Any] = []
        sep = "&" if "?" in endpoint else "?"
        page = 1
        while True:
            batch = self.get_json(f"{endpoint}{sep}per_page=100&page={page}")
            if not batch or not isinstance(batch, list):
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


def _get_materials_branch_repos(seed: dict[str, Any]) -> list[str]:
    return list(seed.get("materials_branch_repos") or seed.get("tracked_branch_repos") or [])


def fetch_live_state(seed: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    """Query GitHub for all public non-fork repos, STUDY.yml files, L2 hubs, and all research/* branches."""
    owner = seed["owner"]
    excluded = set(seed.get("excluded_repos", []))
    materials_branch_set = set(_get_materials_branch_repos(seed))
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
                        if Path(path).name not in {"STUDY.yml", "STUDY.yaml", "STUDY.json"}:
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

    # Scan research/* branches across ALL public non-fork repositories via paginated GraphQL
    branch_query = """
    query($owner: String!, $name: String!, $cursor: String) {
      repository(owner: $owner, name: $name) {
        refs(refPrefix: "refs/heads/research/", first: 100, after: $cursor) {
          pageInfo { hasNextPage endCursor }
          nodes {
            name
            target { ... on Commit { oid committedDate messageHeadline } }
          }
        }
      }
    }
    """
    branches_snapshot: dict[str, Any] = {
        "owner": owner,
        "materials_branch_repos": _get_materials_branch_repos(seed),
        "repos": {},
    }
    for entry in sorted(merged_repos, key=lambda r: r["repo"]):
        repo_name = entry["repo"]
        default_branch = entry.get("default_branch") or "main"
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

        if not nodes:
            continue

        research_branches: list[dict[str, Any]] = []
        compute_ahead = len(nodes) <= 10
        for node in nodes:
            short = node["name"]
            full_name = short if short.startswith("research/") else f"research/{short}"
            target = node.get("target") or {}
            ahead_by: int | None = None
            if compute_ahead:
                cmp = client.get_json(
                    f"repos/{owner}/{repo_name}/compare/{urllib.parse.quote(default_branch, safe='')}...{urllib.parse.quote(full_name, safe='/')}"
                )
                if isinstance(cmp, dict) and isinstance(cmp.get("ahead_by"), int):
                    ahead_by = cmp["ahead_by"]
            rec: dict[str, Any] = {
                "name": full_name,
                "sha": (target.get("oid") or "")[:7],
                "date": (target.get("committedDate") or "")[:10],
                "headline": target.get("messageHeadline") or "",
                "domain": entry.get("domain", "unclassified"),
                "in_materials_map": repo_name in materials_branch_set,
                "bucket": (
                    classify_materials_branch(full_name)
                    if repo_name in {"microstructure-transport-limits", "pem-load-transfer-audit"}
                    else "repo-extension"
                ),
                "url": f"https://github.com/{owner}/{repo_name}/tree/{urllib.parse.quote(full_name, safe='/')}",
            }
            if ahead_by is not None:
                rec["ahead_by"] = ahead_by
            research_branches.append(rec)

        research_branches.sort(key=lambda x: (x["date"], x["name"]), reverse=True)
        branches_snapshot["repos"][repo_name] = research_branches

    l2_studies.sort(key=lambda x: (x.get("date", ""), x.get("id", "")), reverse=True)
    merged_repos.sort(key=lambda r: (r.get("priority", 500), r.get("repo", "")))
    return merged_repos, l2_studies, branches_snapshot


def load_offline_state(
    seed: dict[str, Any],
    live_snapshot_path: Path,
    branches_snapshot_path: Path,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any], bool]:
    """Load state from persisted live snapshots when available so offline matches live output.

    Returns (repos, l2_studies, branches_snapshot, used_live_snapshot).
    """
    owner = seed["owner"]
    branches_snapshot = (
        json.loads(branches_snapshot_path.read_text(encoding="utf-8"))
        if branches_snapshot_path.exists()
        else {"owner": owner, "materials_branch_repos": _get_materials_branch_repos(seed), "repos": {}}
    )
    branches_snapshot.setdefault("materials_branch_repos", _get_materials_branch_repos(seed))

    if live_snapshot_path.exists():
        snap = json.loads(live_snapshot_path.read_text(encoding="utf-8"))
        seed_by_repo = {item["repo"]: dict(item) for item in seed["repositories"]}
        repos: list[dict[str, Any]] = []
        for r in snap.get("repositories", []):
            merged = dict(r)
            if merged.get("metadata_source") != "STUDY.yml" and merged["repo"] in seed_by_repo:
                # Overlay curated seed prose/priority while preserving live releases/topics/pushed_at
                s = seed_by_repo[merged["repo"]]
                for key in (
                    "title_zh",
                    "title_en",
                    "domain",
                    "subfield",
                    "level",
                    "status",
                    "date",
                    "updated",
                    "priority",
                    "featured_priority",
                    "promoted",
                    "verification",
                    "entry",
                    "reproduce_entry",
                    "featured_links",
                    "featured_pitch_zh",
                    "summary_zh",
                ):
                    if key in s:
                        merged[key] = s[key]
                    elif key in ("featured_priority", "featured_links", "featured_pitch_zh", "reproduce_entry"):
                        merged.pop(key, None)
            repos.append(merged)
        return repos, list(snap.get("l2_studies", [])), branches_snapshot, True

    # Fallback when no live snapshot exists (caller routes to preview dir rather than overwriting prod)
    repos = []
    for item in seed["repositories"]:
        entry = dict(item)
        entry["url"] = f"https://github.com/{owner}/{entry['repo']}"
        entry.setdefault("default_branch", "main")
        entry.setdefault("topics", [])
        entry.setdefault("latest_release", None)
        entry.setdefault("metadata_source", "seed_catalog")
        repos.append(entry)
    return repos, [], branches_snapshot, False


def _verif_badges(tags: list[str]) -> str:
    if not tags:
        return "—"
    return " · ".join(VERIFICATION_LABELS.get(t, t) for t in tags)


def _blob_link(repo_entry: dict[str, Any], rel_path: str) -> str:
    if rel_path.startswith(("http://", "https://")):
        return rel_path
    url = repo_entry["url"]
    if not rel_path or rel_path == "README.md":
        return url
    branch = repo_entry.get("default_branch") or "main"
    return f"{url}/blob/{branch}/{rel_path.lstrip('/')}"


def _status_release_badge(repo_entry: dict[str, Any]) -> str:
    rel = repo_entry.get("latest_release")
    if rel:
        return f"[`{rel}`]({repo_entry['url']}/releases/tag/{urllib.parse.quote(rel, safe='')})"
    if repo_entry.get("level") == "L2-hub":
        n = repo_entry.get("hub_study_count")
        return f"L2 合集 · {n} 项" if n else "L2 合集"
    if repo_entry.get("status") == "frozen":
        return "已冻结（未打 Release）"
    return "持续更新"


def render_hubs_callout(repos: list[dict[str, Any]]) -> str:
    hubs = [r for r in repos if r.get("level") == "L2-hub"]
    if not hubs:
        return "<!-- no L2 hubs registered yet -->"
    lines: list[str] = []
    for h in hubs:
        n = h.get("hub_study_count")
        count_txt = f"（当前 **{n}** 项专题，含 5 分区中文入门导读）" if n else ""
        lines.append(
            f"> **专题库直达**：[**{h['repo']}**]({h['url']}){count_txt} — {h['summary_zh']}"
        )
    return "\n".join(lines)


def render_featured_section(repos: list[dict[str, Any]]) -> str:
    featured = [r for r in repos if r.get("promoted") and r.get("level") != "L2-hub"]
    featured.sort(
        key=lambda r: (
            r.get("featured_priority", r.get("priority", 500)),
            r.get("priority", 500),
            r.get("repo", ""),
        )
    )
    lines = [
        "| 方向 | 代表成果（一句话结论） | 论文 / 核验入口 | 状态与日期 |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for r in featured:
        sub = SUBFIELD_LABELS.get(r.get("subfield", ""), r.get("subfield", ""))
        pitch = r.get("featured_pitch_zh") or r["summary_zh"]
        raw_links = r.get("featured_links")
        if isinstance(raw_links, list) and raw_links:
            entry_links = [
                f"[{item['label']}]({_blob_link(r, item['url'])})"
                for item in raw_links
                if isinstance(item, dict) and item.get("label") and item.get("url")
            ]
        else:
            entry_links = [f"[报告/导读]({_blob_link(r, r.get('entry', 'README.md'))})"]
            if r.get("reproduce_entry"):
                entry_links.append(f"[复算说明]({_blob_link(r, r['reproduce_entry'])})")
        status_str = f"{_status_release_badge(r)}<br>{r.get('date', '')}"
        lines.append(
            f"| {sub} | [**{r['repo']}**]({r['url']})<br>{pitch} | {' · '.join(entry_links)} | {status_str} |"
        )
    return "\n".join(lines)


def render_domain_table(repos: list[dict[str, Any]], domain: str, include_verif: bool = True) -> str:
    subset = [r for r in repos if r.get("domain") == domain]
    subset.sort(key=lambda r: (r.get("priority", 500), r.get("date", ""), r.get("repo", "")))
    if include_verif:
        lines = [
            "| 仓库与成果 | 子方向 | 核心内容 | 验证与版本/状态 | 日期 |",
            "| :--- | :--- | :--- | :--- | :--- |",
        ]
        for r in subset:
            sub = SUBFIELD_LABELS.get(r.get("subfield", ""), r.get("subfield", ""))
            verif = _verif_badges(r.get("verification", []))
            sr = _status_release_badge(r)
            vr = sr if verif == "—" else f"{verif}<br>{sr}"
            title = r["title_zh"]
            if r.get("level") == "L2-hub" and r.get("hub_study_count"):
                title = f"{title}（{r['hub_study_count']} 项）"
            lines.append(
                f"| [**{r['repo']}**]({r['url']})<br>{title} | {sub} | {r['summary_zh']} | {vr} | {r.get('date', '')} |"
            )
    else:
        lines = [
            "| 仓库 | 类型 | 简介 | 版本 / 状态 | 最近更新 |",
            "| :--- | :--- | :--- | :--- | :--- |",
        ]
        for r in subset:
            sub = SUBFIELD_LABELS.get(r.get("subfield", ""), r.get("subfield", ""))
            lines.append(
                f"| [**{r['repo']}**]({r['url']}) | {sub} | {r['summary_zh']} | {_status_release_badge(r)} | {r.get('updated', r.get('date', ''))} |"
            )
    return "\n".join(lines)


def render_materials_links(repos: list[dict[str, Any]], branches_snapshot: dict[str, Any]) -> str:
    owner = branches_snapshot.get("owner", "SHIN09-git")
    mat_repos = set(branches_snapshot.get("materials_branch_repos") or [])
    repos_map = branches_snapshot.get("repos") or {}
    mat_branch_count = sum(len(v) for k, v in repos_map.items() if k in mat_repos)
    all_branch_count = sum(len(v) for v in repos_map.values())
    hub = next((r for r in repos if r.get("repo") == "materials-identifiability-studies"), None)
    lines: list[str] = []
    if hub:
        n = hub.get("hub_study_count")
        cnt = f"**{n}** 项" if n else "全部"
        lines.append(
            f"- **L2 专题合集仓**：[**materials-identifiability-studies**]({hub['url']})（当前收录 {cnt}多物理场专题，按 5 个子方向提供目录与中文入门导读）。"
        )
    lines.append(
        f"- **材料学 5 仓源分支地图**：[`docs/MATERIALS_BRANCH_MAP.md`](https://github.com/{owner}/{owner}/blob/main/docs/MATERIALS_BRANCH_MAP.md)（已跟踪 {len(mat_repos)} 个材料/凝聚态仓共 **{mat_branch_count}** 条 `research/*` 分支）。"
    )
    lines.append(
        f"- **全账号研究分支总索引**：[`docs/ALL_RESEARCH_BRANCHES.md`](https://github.com/{owner}/{owner}/blob/main/docs/ALL_RESEARCH_BRANCHES.md)（覆盖全部公开非派生仓共 **{all_branch_count}** 条 `research/*` 分支）。"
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
        parts.append("\n### 精选专题子研究（自动发现）\n")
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
    return "\n".join(parts).strip() if parts else "<!-- no extra domains, unclassified repos, or promoted L2 studies yet -->"


def render_materials_branch_map(branches_snapshot: dict[str, Any]) -> str:
    owner = branches_snapshot.get("owner", "SHIN09-git")
    mat_repo_order = list(branches_snapshot.get("materials_branch_repos") or [])
    all_repos_map: dict[str, list[dict[str, Any]]] = branches_snapshot.get("repos", {})
    repos_map = {r: all_repos_map[r] for r in mat_repo_order if all_repos_map.get(r)}
    mtl_branches = repos_map.get("microstructure-transport-limits", [])
    total_mat = sum(len(v) for v in repos_map.values())
    total_all = sum(len(v) for v in all_repos_map.values())

    lines: list[str] = [
        "# 材料学与凝聚态 5 仓源分支地图（自动索引）",
        "",
        f"本页由 [`scripts/build_catalog.py`](../scripts/build_catalog.py) 自动生成，索引已跟踪的 **{len(repos_map)} 个材料/凝聚态仓库**中尚未合入 `main` 的 **{total_mat} 条 `research/*` 源分支**。全账号全部公开项目的 **{total_all} 条**研究分支见 [`docs/ALL_RESEARCH_BRANCHES.md`](ALL_RESEARCH_BRANCHES.md)。",
        "",
        "> **说明**：`microstructure-transport-limits`（93 条）与 `pem-load-transfer-audit`（1 条）的 94 条分支内容已无损汇总至 L2 合集仓 [materials-identifiability-studies](https://github.com/SHIN09-git/materials-identifiability-studies)。本页保留全部原始分支直达入口与跨仓对照。",
        "",
        "## 一、5 仓总览",
        "",
        "| 仓库 | `research/*` 分支数 | 主线主题 |",
        "| :--- | :---: | :--- |",
    ]
    repo_notes = {
        "microstructure-transport-limits": "多物理场微结构表征与反演可辨识性集群（已无损汇总至 L2 合集仓）",
        "lj-two-site-phase-diagram": "二维三角晶格声子稳定性（Lean 证书）与六势阱壁度量",
        "square-lattice-seven-site-bound": "导电率前沿上游源分支（已汇总至 microstructure-transport-limits）与次半窗口",
        "pem-load-transfer-audit": "电化学阻抗谱弛豫时间分布（DRT）双频带可辨识性认证（已无损汇总至 L2 合集仓）",
        "hubbard-pair-correlated-disorder": "高阶微扰与周期超晶格有限原子读出 Lean 形式化",
    }
    for rname, blist in repos_map.items():
        lines.append(
            f"| [`{rname}`](https://github.com/{owner}/{rname}/branches/all) | **{len(blist)}** | {repo_notes.get(rname, '延伸研究分支')} |"
        )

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

    other_mat = [(r, bl) for r, bl in repos_map.items() if r != "microstructure-transport-limits" and bl]
    if other_mat:
        lines.append("## 三、其余 4 仓的延伸分支")
        lines.append("")
        lines.append("| 仓库 | 分支 | 提交日期 | 核心成果摘要 |")
        lines.append("| :--- | :--- | :--- | :--- |")
        for rname, blist in other_mat:
            for item in sorted(blist, key=lambda x: (x.get("date", ""), x["name"]), reverse=True):
                short_name = item["name"].removeprefix("research/")
                headline = item.get("headline", "").replace("|", "\\|")
                lines.append(
                    f"| [`{rname}`](https://github.com/{owner}/{rname}) | [`{short_name}`]({item['url']}) | {item.get('date', '')} | {headline} |"
                )
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def render_all_research_branches(repos: list[dict[str, Any]], branches_snapshot: dict[str, Any]) -> str:
    """Render full-account research/* branch index across ALL public non-fork repositories."""
    owner = branches_snapshot.get("owner", "SHIN09-git")
    mat_set = set(branches_snapshot.get("materials_branch_repos") or [])
    repos_map: dict[str, list[dict[str, Any]]] = branches_snapshot.get("repos", {})
    repo_domain = {r["repo"]: r.get("domain", "unclassified") for r in repos}
    total_all = sum(len(v) for v in repos_map.values())
    non_mat_entries: list[tuple[str, dict[str, Any]]] = []
    for rname, blist in sorted(repos_map.items()):
        if rname not in mat_set:
            for b in blist:
                non_mat_entries.append((rname, b))

    lines: list[str] = [
        f"# 全账号公开研究分支总索引（共 {total_all} 条）",
        "",
        f"本页由 [`scripts/build_catalog.py`](../scripts/build_catalog.py) 自动扫描 `SHIN09-git` 下**全部公开非派生仓库**的 `research/*` 分支生成（共覆盖 **{len(repos_map)} 个仓库、{total_all} 条分支**）。注：分支数不直接等同于独立论文或结论数；各分支独立于各自仓库的冻结 `main` 版本。",
        "",
        "## 一、各仓库分支汇总",
        "",
        "| 领域 | 仓库 | `research/*` 分支数 | 详细入口 |",
        "| :--- | :--- | :---: | :--- |",
    ]

    domain_order = ["materials-science", "math-physics", "software"]
    ordered_repos = sorted(
        repos_map.keys(),
        key=lambda r: (
            domain_order.index(repo_domain.get(r, "z")) if repo_domain.get(r) in domain_order else 99,
            -len(repos_map[r]),
            r,
        ),
    )
    for rname in ordered_repos:
        dom = DOMAIN_LABELS.get(repo_domain.get(rname, ""), repo_domain.get(rname, "未分类"))
        detail = "[材料 5 仓地图](MATERIALS_BRANCH_MAP.md)" if rname in mat_set else "见下方第二节"
        lines.append(
            f"| {dom} | [`{rname}`](https://github.com/{owner}/{rname}/branches/all) | **{len(repos_map[rname])}** | {detail} |"
        )

    lines.extend(
        [
            "",
            f"## 二、材料 5 仓之外的数理与软件研究分支（共 {len(non_mat_entries)} 条）",
            "",
            "| 领域 | 仓库 | 分支 | 领先 `main` 提交数 | 提交日期 | 最新提交摘要 |",
            "| :--- | :--- | :--- | :---: | :--- | :--- |",
        ]
    )
    non_mat_entries.sort(key=lambda pair: (-(pair[1].get("ahead_by") or 0), pair[0], pair[1]["name"]))
    for rname, item in non_mat_entries:
        dom = DOMAIN_LABELS.get(repo_domain.get(rname, ""), repo_domain.get(rname, "未分类"))
        short_name = item["name"].removeprefix("research/")
        ahead = str(item["ahead_by"]) if item.get("ahead_by") is not None else "—"
        headline = item.get("headline", "").replace("|", "\\|")
        lines.append(
            f"| {dom} | [`{rname}`](https://github.com/{owner}/{rname}) | [`{short_name}`]({item['url']}) | {ahead} | {item.get('date', '')} | {headline} |"
        )

    lines.extend(
        [
            "",
            "## 三、材料与凝聚态 5 仓研究分支",
            "",
            "- 完整分类清单见 [`docs/MATERIALS_BRANCH_MAP.md`](MATERIALS_BRANCH_MAP.md)；其中 `microstructure-transport-limits`（93 条）与 `pem-load-transfer-audit`（1 条）的全部专题已无损归档至 [materials-identifiability-studies](https://github.com/SHIN09-git/materials-identifiability-studies)。",
            "",
        ]
    )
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
    total_all_branches = sum(len(v) for v in branches_snapshot.get("repos", {}).values())
    other_part = f" · 其他方向 **{other_count}** 个" if other_count else ""
    l2_part = f" · L2 专题 **{total_l2}** 项" if total_l2 else ""
    all_br_url = f"https://github.com/{owner}/{owner}/blob/main/docs/ALL_RESEARCH_BRANCHES.md"
    return (
        f"> 当前自动收录：材料学 **{mat_count}** 仓 · 数学与物理 **{mp_count}** 仓 · "
        f"软件与 AI 工具 **{sw_count}** 仓{other_part}{l2_part} · [全账号研究分支 **{total_all_branches}** 条]({all_br_url})"
    )


def build_all(mode: str, root: Path = ROOT_DIR, output_dir: Path | None = None) -> dict[str, Any]:
    seed_path = root / "data" / "seed_catalog.json"
    live_snapshot_path = root / "data" / "live_repos_snapshot.json"
    branches_snapshot_path = root / "data" / "branches_snapshot.json"
    readme_src = root / "README.md"

    seed = json.loads(seed_path.read_text(encoding="utf-8"))
    used_live_snapshot = True
    if mode == "live":
        repos, l2_studies, branches_snapshot = fetch_live_state(seed)
        live_snapshot_path.write_text(
            json.dumps(
                {
                    "schema_version": seed.get("schema_version", "1.0"),
                    "owner": seed["owner"],
                    "repositories": repos,
                    "l2_studies": l2_studies,
                },
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        branches_snapshot_path.write_text(json.dumps(branches_snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    else:
        repos, l2_studies, branches_snapshot, used_live_snapshot = load_offline_state(
            seed, live_snapshot_path, branches_snapshot_path
        )

    # Safety guard: if offline mode lacks live_repos_snapshot.json, never overwrite production root files
    target_root = output_dir if output_dir is not None else root
    if mode == "offline" and not used_live_snapshot and output_dir is None:
        target_root = root / "preview"
        print(
            f"WARN: {live_snapshot_path} not found; writing offline seed preview to {target_root} "
            "instead of overwriting production README.md.",
            file=sys.stderr,
        )

    (target_root / "docs").mkdir(parents=True, exist_ok=True)
    readme_dst = target_root / "README.md"
    mat_branch_map_dst = target_root / "docs" / "MATERIALS_BRANCH_MAP.md"
    all_branch_map_dst = target_root / "docs" / "ALL_RESEARCH_BRANCHES.md"
    catalog_dst = target_root / "catalog.json"

    repos.sort(key=lambda r: (r.get("priority", 500), r.get("repo", "")))
    hub_study_total = sum(int(r.get("hub_study_count", 0)) for r in repos)
    mat_repo_set = set(branches_snapshot.get("materials_branch_repos") or [])
    repos_map = branches_snapshot.get("repos") or {}

    catalog = {
        "schema_version": seed.get("schema_version", "1.0"),
        "owner": seed["owner"],
        "mode": mode,
        "used_live_snapshot": used_live_snapshot,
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
            "materials_tracked_branches": sum(len(v) for k, v in repos_map.items() if k in mat_repo_set),
            "all_research_branches": sum(len(v) for v in repos_map.values()),
        },
        "repositories": repos,
        "l2_studies": l2_studies,
        "research_branches": repos_map,
    }
    catalog_dst.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    mat_branch_map_dst.write_text(render_materials_branch_map(branches_snapshot), encoding="utf-8")
    all_branch_map_dst.write_text(render_all_research_branches(repos, branches_snapshot), encoding="utf-8")

    readme = readme_src.read_text(encoding="utf-8")
    readme = replace_marker(readme, "STATS", render_stats_line(repos, l2_studies, branches_snapshot))
    readme = replace_marker(readme, "HUBS", render_hubs_callout(repos))
    readme = replace_marker(readme, "FEATURED", render_featured_section(repos))
    readme = replace_marker(readme, "MATERIALS-TABLE", render_domain_table(repos, "materials-science", include_verif=True))
    readme = replace_marker(readme, "MATERIALS-LINKS", render_materials_links(repos, branches_snapshot))
    readme = replace_marker(readme, "MATH-PHYSICS-TABLE", render_domain_table(repos, "math-physics", include_verif=True))
    readme = replace_marker(readme, "SOFTWARE-TABLE", render_domain_table(repos, "software", include_verif=False))
    readme = replace_marker(readme, "UNCLASSIFIED", render_unclassified_section(repos, l2_studies))
    readme_dst.write_text(readme, encoding="utf-8")
    return catalog


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Build SHIN09-git research catalog and profile README.")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--live", action="store_true", help="Query live GitHub API for repos, STUDY.yml, and branches.")
    group.add_argument("--offline", action="store_true", help="Rebuild deterministically from persisted data/ snapshots.")
    parser.add_argument("--output-dir", type=Path, default=None, help="Optional preview directory instead of overwriting root.")
    args = parser.parse_args(argv[1:])

    mode = "live" if args.live else "offline"
    catalog = build_all(mode=mode, output_dir=args.output_dir)
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    print(f"[{ts}] Rebuilt catalog ({mode}): {json.dumps(catalog['counts'], ensure_ascii=False)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
