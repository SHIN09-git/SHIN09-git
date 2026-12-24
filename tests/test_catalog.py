#!/usr/bin/env python3
"""Unit and integration tests for STUDY.yml validator and catalog builder (stdlib only)."""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_catalog  # noqa: E402
import validate_study  # noqa: E402


class TestValidateStudy(unittest.TestCase):
    def test_template_is_valid(self) -> None:
        study = validate_study.load_study_file(ROOT / "templates" / "STUDY.yml")
        errors = validate_study.validate_study_dict(study, source="templates/STUDY.yml")
        self.assertEqual(errors, [])
        self.assertEqual(study["domain"], "materials-science")
        self.assertEqual(study["verification"], ["python-exact"])
        self.assertIs(study["promoted"], False)

    def test_seed_catalog_is_valid(self) -> None:
        errors = validate_study.validate_seed_catalog(ROOT / "data" / "seed_catalog.json")
        self.assertEqual(errors, [])

    def test_block_list_and_quotes(self) -> None:
        raw = """
# comment line
id: test-2026-demo
title_zh: "带冒号: 和 # 井号的标题"
domain: biology
subfield: systems-biology
level: L2
status: frozen
date: 2026-12-24
promoted: true
authors: [JIN HANZHE, Antigravity]
verification:
  - lean4
  - python-exact
summary_zh: '单引号说明 # 不应被截断'
"""
        parsed = validate_study.parse_study_yaml(raw)
        self.assertEqual(validate_study.validate_study_dict(parsed), [])
        self.assertEqual(parsed["domain"], "biology")
        self.assertEqual(parsed["authors"], ["JIN HANZHE", "Antigravity"])
        self.assertEqual(parsed["title_zh"], "带冒号: 和 # 井号的标题")
        self.assertEqual(parsed["summary_zh"], "单引号说明 # 不应被截断")
        self.assertEqual(parsed["verification"], ["lean4", "python-exact"])
        self.assertIs(parsed["promoted"], True)

    def test_extra_domain_renders_dedicated_section(self) -> None:
        extra_repo = {
            "repo": "demo-bio-study",
            "title_zh": "示例生物系统研究",
            "domain": "biology",
            "subfield": "systems-biology",
            "summary_zh": "自动生成新领域分区测试。",
            "verification": ["python-exact"],
            "date": "2026-12-24",
            "url": "https://github.com/SHIN09-git/demo-bio-study",
            "latest_release": None,
            "status": "frozen",
        }
        rendered = build_catalog.render_unclassified_section([extra_repo], [])
        self.assertIn("## 其他方向 · `biology`", rendered)
        self.assertIn("已冻结（未打 Release）", rendered)

    def test_rejects_invalid_fields(self) -> None:
        bad = {
            "id": "Bad ID!",
            "title_zh": "测试",
            "domain": "Bad Domain!",
            "subfield": "x",
            "level": "L9",
            "status": "broken",
            "date": "2026/12/24",
            "authors": "not-a-list",
            "verification": ["magic"],
            "promoted": "yes",
            "summary_zh": "ok",
        }
        errs = validate_study.validate_study_dict(bad)
        self.assertGreaterEqual(len(errs), 7)


class TestBranchClassification(unittest.TestCase):
    def test_all_snapshot_mtl_branches_classify_cleanly(self) -> None:
        snap = ROOT / "data" / "branches_snapshot.json"
        if not snap.exists():
            self.skipTest("branches_snapshot.json not yet generated")
        data = json.loads(snap.read_text(encoding="utf-8"))
        mtl = data["repos"].get("microstructure-transport-limits", [])
        self.assertGreaterEqual(len(mtl), 90)
        unclassified = [
            b["name"] for b in mtl if build_catalog.classify_materials_branch(b["name"]) == "other-materials"
        ]
        self.assertEqual(unclassified, [], f"Unexpected unclassified branches: {unclassified}")

    def test_all_account_branches_include_non_materials_repos(self) -> None:
        snap = ROOT / "data" / "branches_snapshot.json"
        if not snap.exists():
            self.skipTest("branches_snapshot.json not yet generated")
        data = json.loads(snap.read_text(encoding="utf-8"))
        all_count = sum(len(v) for v in data["repos"].values())
        self.assertGreaterEqual(all_count, 107)
        self.assertIn("contact-process-matrix-obstruction", data["repos"])


class TestOfflineParityAndSafety(unittest.TestCase):
    def test_offline_matches_live_snapshot_and_is_idempotent(self) -> None:
        live_snap = ROOT / "data" / "live_repos_snapshot.json"
        if not live_snap.exists():
            self.skipTest("live_repos_snapshot.json not yet generated")
        live_catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))

        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp) / "repo"
            shutil.copytree(ROOT / "data", dst / "data")
            shutil.copytree(ROOT / "docs", dst / "docs")
            shutil.copy2(ROOT / "README.md", dst / "README.md")

            cat1 = build_catalog.build_all(mode="offline", root=dst)
            readme1 = (dst / "README.md").read_text(encoding="utf-8")
            mat1 = (dst / "docs" / "MATERIALS_BRANCH_MAP.md").read_text(encoding="utf-8")
            all1 = (dst / "docs" / "ALL_RESEARCH_BRANCHES.md").read_text(encoding="utf-8")

            cat2 = build_catalog.build_all(mode="offline", root=dst)
            self.assertEqual(cat1, cat2)
            self.assertEqual(readme1, (dst / "README.md").read_text(encoding="utf-8"))
            self.assertEqual(mat1, (dst / "docs" / "MATERIALS_BRANCH_MAP.md").read_text(encoding="utf-8"))
            self.assertEqual(all1, (dst / "docs" / "ALL_RESEARCH_BRANCHES.md").read_text(encoding="utf-8"))

            # Strict online vs offline parity check
            self.assertEqual(cat1["counts"], live_catalog["counts"])
            self.assertEqual([r["repo"] for r in cat1["repositories"]], [r["repo"] for r in live_catalog["repositories"]])
            self.assertGreaterEqual(cat1["counts"]["total_original_repos"], 23)
            self.assertGreaterEqual(cat1["counts"]["materials_science"], 7)
            self.assertGreaterEqual(cat1["counts"]["l2_hub_studies"], 755)

    def test_featured_section_has_exact_five_items_and_preserved_urls(self) -> None:
        seed = json.loads((ROOT / "data" / "seed_catalog.json").read_text(encoding="utf-8"))
        repos, _, _, _ = build_catalog.load_offline_state(
            seed,
            ROOT / "data" / "live_repos_snapshot.json",
            ROOT / "data" / "branches_snapshot.json",
        )
        rendered = build_catalog.render_featured_section(repos)
        rows = [ln for ln in rendered.splitlines()[2:] if ln.startswith("|")]
        self.assertEqual(len(rows), 5)
        expected_order = [
            "microstructure-transport-limits",
            "lj-two-site-phase-diagram",
            "prime-error-moment-oscillation",
            "contact-process-matrix-obstruction",
            "obelix-error-floor-audit",
        ]
        for row, expected_repo in zip(rows, expected_order):
            self.assertIn(f"[**{expected_repo}**]", row)
        self.assertNotIn("hubbard-pair-correlated-disorder", rendered)
        # Ensure full external URLs are preserved verbatim (not wrapped under /blob/main/)
        self.assertIn(
            "(https://github.com/SHIN09-git/prime-error-moment-oscillation#proof-and-verification)",
            rendered,
        )
        self.assertIn(
            "(https://github.com/SHIN09-git/contact-process-matrix-obstruction/tree/b498df6813ced28896fa2ff883e8dbec24cf5f11/supplements/finite-state-exclusion)",
            rendered,
        )
        self.assertNotIn("/blob/main/https://", rendered)

    def test_missing_live_snapshot_writes_to_preview_without_overwriting_readme(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp) / "repo"
            shutil.copytree(ROOT / "data", dst / "data")
            shutil.copytree(ROOT / "docs", dst / "docs")
            shutil.copy2(ROOT / "README.md", dst / "README.md")
            snap = dst / "data" / "live_repos_snapshot.json"
            if snap.exists():
                snap.unlink()
            sentinel = (dst / "README.md").read_text(encoding="utf-8")

            cat = build_catalog.build_all(mode="offline", root=dst)
            self.assertFalse(cat["used_live_snapshot"])
            # Production README must remain untouched; preview/README.md receives output
            self.assertEqual((dst / "README.md").read_text(encoding="utf-8"), sentinel)
            self.assertTrue((dst / "preview" / "README.md").is_file())


if __name__ == "__main__":
    unittest.main()
