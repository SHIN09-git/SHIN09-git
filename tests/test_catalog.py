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
        }
        rendered = build_catalog.render_unclassified_section([extra_repo], [])
        self.assertIn("## 其他方向 · `biology`", rendered)
        self.assertIn("demo-bio-study", rendered)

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


class TestOfflineBuildIdempotency(unittest.TestCase):
    def test_offline_build_in_tempdir_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp) / "repo"
            shutil.copytree(ROOT / "data", dst / "data")
            shutil.copytree(ROOT / "docs", dst / "docs")
            shutil.copy2(ROOT / "README.md", dst / "README.md")

            cat1 = build_catalog.build_all(mode="offline", root=dst)
            readme1 = (dst / "README.md").read_text(encoding="utf-8")
            map1 = (dst / "docs" / "MATERIALS_BRANCH_MAP.md").read_text(encoding="utf-8")
            json1 = (dst / "catalog.json").read_text(encoding="utf-8")

            cat2 = build_catalog.build_all(mode="offline", root=dst)
            self.assertEqual(cat1, cat2)
            self.assertEqual(readme1, (dst / "README.md").read_text(encoding="utf-8"))
            self.assertEqual(map1, (dst / "docs" / "MATERIALS_BRANCH_MAP.md").read_text(encoding="utf-8"))
            self.assertEqual(json1, (dst / "catalog.json").read_text(encoding="utf-8"))
            self.assertEqual(cat1["counts"]["materials_science"], 6)
            self.assertEqual(cat1["counts"]["math_physics"], 9)
            self.assertEqual(cat1["counts"]["software"], 7)


if __name__ == "__main__":
    unittest.main()
