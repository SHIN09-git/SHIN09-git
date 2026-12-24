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
        self.assertTrue(study.get("title_en"))
        self.assertTrue(study.get("summary_en"))

    def test_seed_catalog_is_valid(self) -> None:
        seed_path = ROOT / "data" / "seed_catalog.json"
        errors = validate_study.validate_seed_catalog(seed_path)
        self.assertEqual(errors, [])
        seed = json.loads(seed_path.read_text(encoding="utf-8"))
        for item in seed["repositories"]:
            self.assertTrue(item.get("title_en"), f"Missing title_en in {item['repo']}")
            self.assertTrue(item.get("summary_en"), f"Missing summary_en in {item['repo']}")

    def test_block_list_and_quotes(self) -> None:
        raw = """
# comment line
id: test-2026-demo
title_en: "Title with: colon and # hash"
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
summary_en: 'Single-quoted summary # not truncated'
summary_zh: '单引号说明 # 不应被截断'
"""
        parsed = validate_study.parse_study_yaml(raw)
        self.assertEqual(validate_study.validate_study_dict(parsed), [])
        self.assertEqual(parsed["domain"], "biology")
        self.assertEqual(parsed["authors"], ["JIN HANZHE", "Antigravity"])
        self.assertEqual(parsed["title_en"], "Title with: colon and # hash")
        self.assertEqual(parsed["title_zh"], "带冒号: 和 # 井号的标题")
        self.assertEqual(parsed["summary_en"], "Single-quoted summary # not truncated")
        self.assertEqual(parsed["summary_zh"], "单引号说明 # 不应被截断")
        self.assertEqual(parsed["verification"], ["lean4", "python-exact"])
        self.assertIs(parsed["promoted"], True)

    def test_extra_domain_renders_dedicated_section(self) -> None:
        extra_repo = {
            "repo": "demo-bio-study",
            "title_en": "Demo systems biology study",
            "title_zh": "示例生物系统研究",
            "domain": "biology",
            "subfield": "systems-biology",
            "summary_en": "Auto-generated extra domain section test.",
            "summary_zh": "自动生成新领域分区测试。",
            "verification": ["python-exact"],
            "date": "2026-12-24",
            "url": "https://github.com/SHIN09-git/demo-bio-study",
            "latest_release": None,
            "status": "frozen",
        }
        rendered_en = build_catalog.render_unclassified_section([extra_repo], [], lang="en")
        self.assertIn("## Other Domain · `biology`", rendered_en)
        self.assertIn("Frozen (no release)", rendered_en)

        rendered_zh = build_catalog.render_unclassified_section([extra_repo], [], lang="zh")
        self.assertIn("## 其他方向 · `biology`", rendered_zh)
        self.assertIn("已冻结（未打 Release）", rendered_zh)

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
            shutil.copy2(ROOT / "README.zh.md", dst / "README.zh.md")

            cat1 = build_catalog.build_all(mode="offline", root=dst)
            readme1 = (dst / "README.md").read_text(encoding="utf-8")
            readme_zh1 = (dst / "README.zh.md").read_text(encoding="utf-8")
            mat1 = (dst / "docs" / "MATERIALS_BRANCH_MAP.md").read_text(encoding="utf-8")
            all1 = (dst / "docs" / "ALL_RESEARCH_BRANCHES.md").read_text(encoding="utf-8")

            cat2 = build_catalog.build_all(mode="offline", root=dst)
            self.assertEqual(cat1, cat2)
            self.assertEqual(readme1, (dst / "README.md").read_text(encoding="utf-8"))
            self.assertEqual(readme_zh1, (dst / "README.zh.md").read_text(encoding="utf-8"))
            self.assertEqual(mat1, (dst / "docs" / "MATERIALS_BRANCH_MAP.md").read_text(encoding="utf-8"))
            self.assertEqual(all1, (dst / "docs" / "ALL_RESEARCH_BRANCHES.md").read_text(encoding="utf-8"))

            # Language checks on both generated READMEs
            self.assertIn("## Selected Highlights", readme1)
            self.assertIn("Auto-indexed:", readme1)
            self.assertIn("## 代表成果 / Selected Highlights", readme_zh1)
            self.assertIn("当前自动收录：", readme_zh1)

            # Strict online vs offline parity check
            self.assertEqual(cat1["counts"], live_catalog["counts"])
            self.assertEqual([r["repo"] for r in cat1["repositories"]], [r["repo"] for r in live_catalog["repositories"]])
            self.assertGreaterEqual(cat1["counts"]["total_original_repos"], 23)
            self.assertGreaterEqual(cat1["counts"]["materials_science"], 7)
            self.assertGreaterEqual(cat1["counts"]["l2_hub_studies"], 755)

    def test_featured_section_has_exact_five_items_and_preserved_urls_in_both_languages(self) -> None:
        seed = json.loads((ROOT / "data" / "seed_catalog.json").read_text(encoding="utf-8"))
        repos, _, _, _ = build_catalog.load_offline_state(
            seed,
            ROOT / "data" / "live_repos_snapshot.json",
            ROOT / "data" / "branches_snapshot.json",
        )
        expected_order = [
            "microstructure-transport-limits",
            "lj-two-site-phase-diagram",
            "prime-error-moment-oscillation",
            "contact-process-matrix-obstruction",
            "obelix-error-floor-audit",
        ]
        for lang, expected_pdf in (("en", "paper-english.pdf"), ("zh", "paper-chinese.pdf")):
            rendered = build_catalog.render_featured_section(repos, lang=lang)
            rows = [ln for ln in rendered.splitlines()[2:] if ln.startswith("|")]
            self.assertEqual(len(rows), 5, f"Expected 5 featured rows in {lang}")
            for row, expected_repo in zip(rows, expected_order):
                self.assertIn(f"[**{expected_repo}**]", row)
            self.assertNotIn("hubbard-pair-correlated-disorder", rendered)
            self.assertIn(expected_pdf, rendered)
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

    def test_missing_live_snapshot_writes_to_preview_without_overwriting_readmes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp) / "repo"
            shutil.copytree(ROOT / "data", dst / "data")
            shutil.copytree(ROOT / "docs", dst / "docs")
            shutil.copy2(ROOT / "README.md", dst / "README.md")
            shutil.copy2(ROOT / "README.zh.md", dst / "README.zh.md")
            snap = dst / "data" / "live_repos_snapshot.json"
            if snap.exists():
                snap.unlink()
            sentinel_en = (dst / "README.md").read_text(encoding="utf-8")
            sentinel_zh = (dst / "README.zh.md").read_text(encoding="utf-8")

            cat = build_catalog.build_all(mode="offline", root=dst)
            self.assertFalse(cat["used_live_snapshot"])
            # Production READMEs must remain untouched; preview/ receives output
            self.assertEqual((dst / "README.md").read_text(encoding="utf-8"), sentinel_en)
            self.assertEqual((dst / "README.zh.md").read_text(encoding="utf-8"), sentinel_zh)
            self.assertTrue((dst / "preview" / "README.md").is_file())
            self.assertTrue((dst / "preview" / "README.zh.md").is_file())


if __name__ == "__main__":
    unittest.main()
