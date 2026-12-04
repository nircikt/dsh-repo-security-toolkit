#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate the user-level repo-security-toolkit DSH skill."""

from __future__ import annotations

import re
import sys
from pathlib import Path

SKILL_DIR = Path(r"D:\DSH NEXT\Harness\dsh-home\skills\repo-security-toolkit")
SKILL_FILE = SKILL_DIR / "SKILL.md"
REQUIRED_SECTIONS = [
    "## 何时使用",
    "## 核心流程",
    "## 逆向工程",
    "## 抓包与协议分析",
    "## 破解与补丁",
    "## 反代与中转",
    "## 自动化注册",
    "## 验证与回滚",
    "## 数据来源与索引",
]


def force_utf8() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


def validate_skill_file(path: Path) -> list[str]:
    errors: list[str] = []
    if not path.exists():
        return [f"missing skill file: {path}"]
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append("frontmatter must start with YAML delimiter ---")
    else:
        end = text.find("\n---", 4)
        if end < 0:
            errors.append("frontmatter has no closing delimiter")
        else:
            fm = text[4:end]
            if not re.search(r"^name:\s*repo-security-toolkit\s*$", fm, re.M):
                errors.append("frontmatter name is not repo-security-toolkit")
            if not re.search(r"^description:\s+\S", fm, re.M):
                errors.append("frontmatter description is missing or empty")
            if not re.search(r"^whenToUse:\s+\S", fm, re.M):
                errors.append("frontmatter whenToUse is missing or empty")
    body = text
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end >= 0:
            body = text[end + 4:].lstrip()
    for section in REQUIRED_SECTIONS:
        if section not in body:
            errors.append(f"missing required section: {section}")
    required_files = [
        "resources/categories.md",
        "resources/repo-index.jsonl",
        "resources/workflows.md",
        "scripts/repo_harness.py",
        "scripts/check_coverage.py",
    ]
    for rel in required_files:
        candidate = SKILL_DIR / rel
        if not candidate.exists():
            errors.append(f"missing required resource: {rel}")
    return errors


def main() -> int:
    force_utf8()
    errors = validate_skill_file(SKILL_FILE)
    if errors:
        print("FAIL: " + str(len(errors)))
        for error in errors:
            print("- " + error)
        return 1
    print("PASS: skill path=" + str(SKILL_FILE))
    print("PASS: frontmatter name/description/whenToUse valid")
    print("PASS: all required sections and resources present")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())