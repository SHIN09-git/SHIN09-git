#!/usr/bin/env python3
"""Zero-dependency parser and schema validator for STUDY.yml / STUDY.json and seed_catalog.json."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

CORE_DOMAINS = {"materials-science", "math-physics", "software"}
ALLOWED_LEVELS = {"L1", "L2", "L2-hub"}
ALLOWED_STATUS = {"frozen", "active", "archived"}
ALLOWED_VERIFICATION = {
    "lean4",
    "interval-certificate",
    "integer-certificate",
    "python-exact",
    "empirical-audit",
    "simulation",
}
REQUIRED_STUDY_FIELDS = ("id", "title_zh", "domain", "subfield", "level", "status", "date", "summary_zh")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
DOMAIN_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")


def _strip_inline_comment(text: str) -> str:
    in_single = False
    in_double = False
    for i, ch in enumerate(text):
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            if i == 0 or text[i - 1].isspace():
                return text[:i].rstrip()
    return text.rstrip()


def _parse_scalar(raw: str) -> Any:
    val = raw.strip()
    if not val:
        return ""
    if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
        if val.startswith('"'):
            try:
                return json.loads(val)
            except json.JSONDecodeError:
                return val[1:-1]
        return val[1:-1]
    lower = val.lower()
    if lower == "true":
        return True
    if lower == "false":
        return False
    if lower in {"null", "~"}:
        return None
    if re.fullmatch(r"-?\d+", val):
        return int(val)
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        if not inner:
            return []
        items: list[Any] = []
        buf: list[str] = []
        in_s = False
        in_d = False
        for ch in inner:
            if ch == "'" and not in_d:
                in_s = not in_s
                buf.append(ch)
            elif ch == '"' and not in_s:
                in_d = not in_d
                buf.append(ch)
            elif ch == "," and not in_s and not in_d:
                items.append(_parse_scalar("".join(buf)))
                buf = []
            else:
                buf.append(ch)
        if buf:
            items.append(_parse_scalar("".join(buf)))
        return items
    return val


def parse_study_yaml(text: str) -> dict[str, Any]:
    """Parse flat STUDY.yml (key: scalar, inline lists, or block lists) using stdlib only."""
    data: dict[str, Any] = {}
    current_list_key: str | None = None
    for lineno, raw_line in enumerate(text.splitlines(), 1):
        stripped = _strip_inline_comment(raw_line)
        if not stripped.strip():
            continue
        if re.match(r"^\s*-\s+", stripped):
            if current_list_key is None:
                raise ValueError(f"Line {lineno}: list item without preceding key")
            item_raw = re.sub(r"^\s*-\s+", "", stripped, count=1)
            data[current_list_key].append(_parse_scalar(item_raw))
            continue
        if ":" not in stripped:
            raise ValueError(f"Line {lineno}: expected 'key: value', got {raw_line!r}")
        key, rest = stripped.split(":", 1)
        key = key.strip()
        if not key:
            raise ValueError(f"Line {lineno}: empty key")
        rest_clean = rest.strip()
        if rest_clean == "":
            data[key] = []
            current_list_key = key
        else:
            data[key] = _parse_scalar(rest_clean)
            current_list_key = None
    return data


def load_study_file(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        obj = json.loads(text)
        if not isinstance(obj, dict):
            raise ValueError(f"{path}: JSON root must be an object")
        return obj
    return parse_study_yaml(text)


def validate_study_dict(entry: dict[str, Any], source: str = "<memory>") -> list[str]:
    errors: list[str] = []
    for field in REQUIRED_STUDY_FIELDS:
        val = entry.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            errors.append(f"{source}: missing required field '{field}'")

    study_id = entry.get("id")
    if isinstance(study_id, str) and not ID_RE.match(study_id):
        errors.append(f"{source}: invalid id '{study_id}' (use lowercase a-z, 0-9, '-', '_', '.')")

    domain = entry.get("domain")
    if not isinstance(domain, str) or not DOMAIN_RE.match(domain):
        errors.append(f"{source}: domain '{domain}' must be a lowercase slug matching [a-z0-9-]+")

    level = entry.get("level")
    if level not in ALLOWED_LEVELS:
        errors.append(f"{source}: level '{level}' not in {sorted(ALLOWED_LEVELS)}")

    status = entry.get("status")
    if status not in ALLOWED_STATUS:
        errors.append(f"{source}: status '{status}' not in {sorted(ALLOWED_STATUS)}")

    date = entry.get("date")
    if not isinstance(date, str) or not DATE_RE.match(date):
        errors.append(f"{source}: date '{date}' must match YYYY-MM-DD")

    updated = entry.get("updated")
    if updated is not None and (not isinstance(updated, str) or not DATE_RE.match(updated)):
        errors.append(f"{source}: updated '{updated}' must match YYYY-MM-DD")

    authors = entry.get("authors")
    if authors is not None:
        if not isinstance(authors, list) or not all(isinstance(x, str) and x.strip() for x in authors):
            errors.append(f"{source}: authors must be a list of non-empty strings")

    verif = entry.get("verification", [])
    if not isinstance(verif, list):
        errors.append(f"{source}: verification must be a list")
    else:
        for item in verif:
            if item not in ALLOWED_VERIFICATION:
                errors.append(f"{source}: unknown verification tag '{item}'")

    promoted = entry.get("promoted", False)
    if not isinstance(promoted, bool):
        errors.append(f"{source}: promoted must be boolean true/false")

    for opt_str in ("title_en", "summary_en", "entry", "entry_en", "entry_zh"):
        val = entry.get(opt_str)
        if val is not None and not isinstance(val, str):
            errors.append(f"{source}: {opt_str} must be a string")

    studies_dirs = entry.get("studies_dirs")
    if studies_dirs is not None:
        if not isinstance(studies_dirs, list) or not all(isinstance(x, str) and x for x in studies_dirs):
            errors.append(f"{source}: studies_dirs must be a list of non-empty strings")

    return errors


def validate_seed_catalog(path: Path) -> list[str]:
    obj = json.loads(path.read_text(encoding="utf-8"))
    errors: list[str] = []
    repos = obj.get("repositories")
    if not isinstance(repos, list):
        return [f"{path}: 'repositories' must be a list"]
    seen_ids: set[str] = set()
    seen_repos: set[str] = set()
    for idx, item in enumerate(repos):
        src = f"{path}[{idx}]({item.get('repo', '?')})"
        if not item.get("repo"):
            errors.append(f"{src}: missing 'repo'")
        elif item["repo"] in seen_repos:
            errors.append(f"{src}: duplicate repo '{item['repo']}'")
        else:
            seen_repos.add(item["repo"])
        study_id = item.get("id")
        if study_id in seen_ids:
            errors.append(f"{src}: duplicate id '{study_id}'")
        elif isinstance(study_id, str):
            seen_ids.add(study_id)
        errors.extend(validate_study_dict(item, source=src))
    return errors


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: python3 scripts/validate_study.py <STUDY.yml|seed_catalog.json> [...]", file=sys.stderr)
        return 2
    all_errors: list[str] = []
    for arg in argv[1:]:
        p = Path(arg)
        if not p.exists():
            all_errors.append(f"{p}: file not found")
            continue
        try:
            if p.name == "seed_catalog.json":
                all_errors.extend(validate_seed_catalog(p))
            else:
                study = load_study_file(p)
                all_errors.extend(validate_study_dict(study, source=str(p)))
        except Exception as exc:  # noqa: BLE001
            all_errors.append(f"{p}: parse error: {exc}")
    if all_errors:
        for err in all_errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print(f"OK: validated {len(argv) - 1} file(s) with 0 errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
