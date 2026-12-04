#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DSH skill installer for repo-security-toolkit.

Cross-platform (Windows/Linux/macOS). Locates the user-level DSH skills
directory, copies the skill bundle into it, and optionally restores the
knowledge snapshot next to the workspace.

Usage:
  python install.py            # install skill only
  python install.py --with-knowledge <workspace-root>
  python install.py --uninstall
  python install.py --dry-run
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path


def force_utf8() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


SKILL_NAME = "repo-security-toolkit"
PKG_DIR = Path(__file__).resolve().parent
SKILL_SRC = PKG_DIR / "skills" / SKILL_NAME
KNOWLEDGE_SRC = PKG_DIR / "knowledge-snapshot"


def candidate_skill_dirs() -> list[Path]:
    env = os.environ.get("DSH_HOME")
    roots: list[Path] = []
    if env:
        roots.append(Path(env))
    roots.append(Path.home() / ".dsh")
    roots.append(Path.home() / ".agents")
    return roots


def find_skills_dir(explicit: str | None) -> Path:
    if explicit:
        p = Path(explicit)
        p.mkdir(parents=True, exist_ok=True)
        return p
    for root in candidate_skill_dirs():
        skills = root / "skills"
        if root.exists() and skills.exists():
            return skills
    # default: create under ~/.dsh
    fallback = Path.home() / ".dsh" / "skills"
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback


def verify_bundle() -> list[str]:
    errors: list[str] = []
    skill_md = SKILL_SRC / "SKILL.md"
    if not skill_md.exists():
        errors.append(f"missing {skill_md}")
    else:
        text = skill_md.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append("SKILL.md frontmatter missing")
        for token in ("name:", "description:", "whenToUse:"):
            if token not in text.split("---", 2)[1]:
                errors.append(f"SKILL.md frontmatter missing {token}")
    for rel in ("resources/repo-index.jsonl", "resources/categories.md", "resources/workflows.md", "scripts/validate_skill.py", "scripts/check_coverage.py", "scripts/repo_harness.py"):
        if not (SKILL_SRC / rel).exists():
            errors.append(f"missing bundled file {rel}")
    idx = SKILL_SRC / "resources" / "repo-index.jsonl"
    if idx.exists():
        lines = [ln for ln in idx.read_text(encoding="utf-8").splitlines() if ln.strip()]
        if len(lines) != 422:
            errors.append(f"repo-index.jsonl has {len(lines)} lines, expected 422")
    return errors


def install(skills_dir: Path, dry_run: bool) -> int:
    errors = verify_bundle()
    if errors:
        print("FAIL bundle verification:")
        for e in errors:
            print("  -", e)
        return 1
    target = skills_dir / SKILL_NAME
    print(f"skills dir : {skills_dir}")
    print(f"target     : {target}")
    if dry_run:
        print("dry-run    : no changes written")
        return 0
    if target.exists():
        backup = skills_dir / f"{SKILL_NAME}.bak"
        if backup.exists():
            shutil.rmtree(backup, ignore_errors=True)
        shutil.move(str(target), str(backup))
        print(f"existing skill moved to {backup}")
    shutil.copytree(SKILL_SRC, target)
    print("PASS: skill installed")
    print(f"verify with: python \"{target}/scripts/validate_skill.py\"")
    return 0


def install_knowledge(workspace: Path, dry_run: bool) -> int:
    if not KNOWLEDGE_SRC.exists():
        print("no knowledge-snapshot in package; skip")
        return 0
    dest = workspace / "repo-hunt" / "knowledge"
    print(f"knowledge  : {KNOWLEDGE_SRC} -> {dest}")
    if dry_run:
        return 0
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        shutil.rmtree(dest, ignore_errors=True)
    shutil.copytree(KNOWLEDGE_SRC, dest)
    print("PASS: knowledge snapshot restored")
    return 0


def uninstall(skills_dir: Path, dry_run: bool) -> int:
    target = skills_dir / SKILL_NAME
    backup = skills_dir / f"{SKILL_NAME}.bak"
    print(f"skills dir : {skills_dir}")
    if dry_run:
        print(f"would remove {target}; would restore {backup} if present")
        return 0
    if backup.exists():
        if target.exists():
            shutil.rmtree(target, ignore_errors=True)
        shutil.move(str(backup), str(target))
        print("PASS: previous version restored")
    elif target.exists():
        shutil.rmtree(target, ignore_errors=True)
        print("PASS: skill removed")
    else:
        print("nothing to uninstall")
    return 0


def main() -> int:
    force_utf8()
    parser = argparse.ArgumentParser(description="Install/uninstall repo-security-toolkit DSH skill")
    parser.add_argument("--skills-dir", help="explicit skills directory (default: auto-detect ~/.dsh/skills)")
    parser.add_argument("--with-knowledge", help="workspace root to restore knowledge snapshot into")
    parser.add_argument("--uninstall", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    skills_dir = find_skills_dir(args.skills_dir)
    if args.uninstall:
        return uninstall(skills_dir, args.dry_run)
    rc = install(skills_dir, args.dry_run)
    if rc == 0 and args.with_knowledge:
        rc = install_knowledge(Path(args.with_knowledge).expanduser().resolve(), args.dry_run)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
