#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""repo-hunt harness: parse, snapshot, verify (skill copy)."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


def force_utf8() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


def normalize_repo(url: str) -> str:
    parsed = urlparse(url.strip())
    if parsed.netloc.lower() not in {"github.com", "www.github.com"}:
        return ""
    parts = [p for p in parsed.path.split("/") if p]
    if len(parts) < 2:
        return ""
    owner, repo = parts[0].lower(), parts[1].lower()
    repo = re.sub(r"\.git$", "", repo)
    return f"{owner}/{repo}"


def parse_readme(readme: Path) -> list[dict[str, str]]:
    text = readme.read_text(encoding="utf-8")
    category = "uncategorized"
    records: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("## "):
            category = line[3:].strip()
            continue
        for url in re.findall(r"https://github\.com/[^\s`|]+", line):
            repo = normalize_repo(url)
            if not repo:
                continue
            key = (repo, category)
            if key in seen:
                continue
            seen.add(key)
            records.append({"repo": repo, "url": f"https://github.com/{repo}", "category": category})
    return records


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def cmd_list(args: argparse.Namespace) -> int:
    rows = parse_readme(Path(args.readme))
    unique = sorted({row["repo"] for row in rows})
    write_json(Path(args.json), {"readme": str(args.readme), "category_rows": rows, "unique_repos": unique, "counts": {"category_rows": len(rows), "unique_repos": len(unique)}})
    print(f"category_rows={len(rows)} unique_repos={len(unique)}")
    return 0


def cmd_manifest(args: argparse.Namespace) -> int:
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    rows = data["category_rows"] if isinstance(data, dict) and "category_rows" in data else data
    repos = sorted({row["repo"] for row in rows})
    out = Path(args.json)
    existing = {row["repo"]: row for row in read_jsonl(out)}
    if args.limit and len(repos) - len(existing) > args.limit:
        repos = repos[len(existing) : len(existing) + args.limit]
    now = datetime.now(timezone.utc).isoformat()
    for repo in repos:
        if repo in existing:
            continue
        cmd = ["gh", "api", f"repos/{repo}", "--jq", "{repo:.full_name,description:.description,language:.language,license:.license.spdx_id,default_branch:.default_branch,archived:.archived,pushed_at:.pushed_at,stars:.stargazers_count,topics:.topics,html_url:.html_url}"]
        proc = subprocess.run(cmd, capture_output=True, text=False, encoding="utf-8", errors="replace")
        row = {"repo": repo, "queried_at": now, "command": "gh api repos/" + repo, "exit_code": proc.returncode}
        if proc.returncode == 0:
            row.update(json.loads(proc.stdout or "{}"))
        else:
            row["stderr"] = proc.stderr[-1000:]
        existing[repo] = row
        print(f"{repo}: {row.get('status', 'ok')} {(row.get('description') or '')[:80]}", flush=True)
        if args.sleep:
            time.sleep(args.sleep)
    write_jsonl(out, list(existing.values()))
    print(f"manifest_rows={len(existing)}")
    return 0


def sparse_checkout(repo: str, target: Path) -> str:
    if target.exists():
        return "exists"
    target.parent.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(["git", "clone", "--depth", "1", "--filter=blob:none", "--sparse", f"https://github.com/{repo}.git", str(target)], capture_output=True, text=False, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        return f"clone_failed: {proc.stderr[-500:]}"
    subprocess.run(["git", "sparse-checkout", "set", "README.md", "LICENSE", "LICENSE.md", "setup.py", "pyproject.toml", "package.json", "Cargo.toml", "go.mod", "Dockerfile", "docs", "examples", "scripts"], cwd=target, capture_output=True, text=False, encoding="utf-8", errors="replace")
    return "cloned"


def cmd_snapshot(args: argparse.Namespace) -> int:
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    rows = data["category_rows"] if isinstance(data, dict) and "category_rows" in data else data
    seen: set[str] = set()
    selected: list[tuple[str, str, str]] = []
    for row in rows:
        if row["repo"] in seen:
            continue
        seen.add(row["repo"])
        selected.append((row["repo"], row["category"], row["url"]))
    if args.limit:
        selected = selected[: args.limit]
    root = Path(args.root)
    state = Path(args.state)
    records = read_jsonl(state)
    existing = {r["repo"]: r for r in records}
    for repo, category, url in selected:
        target = root / category.replace("/", "__") / repo.replace("/", "__")
        status = sparse_checkout(repo, target)
        rec = {"repo": repo, "category": category, "url": url, "path": str(target), "status": status, "updated_at": datetime.now(timezone.utc).isoformat()}
        existing[repo] = rec
        print(f"{repo} | {category} | {status}", flush=True)
    write_jsonl(state, list(existing.values()))
    print(f"snapshot_records={len(existing)}")
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    rows = parse_readme(Path(args.readme))
    unique = sorted({r["repo"] for r in rows})
    state = read_jsonl(Path(args.state))
    by_repo = {r["repo"]: r for r in state}
    counts = {"unique_repos": len(unique), "snapshot_records": len(by_repo), "snapshotted": sum(1 for r in by_repo if Path(r.get("path", "")).exists())}
    missing = [r for r in unique if r not in by_repo]
    write_json(Path(args.json), {"readme": str(args.readme), "counts": counts, "missing": missing, "state": str(args.state)})
    print(json.dumps(counts, ensure_ascii=False))
    print(f"missing_count={len(missing)}")
    return 0


def main() -> int:
    force_utf8()
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_list = sub.add_parser("list")
    p_list.add_argument("--readme", required=True)
    p_list.add_argument("--json", required=True)
    p_list.set_defaults(func=cmd_list)
    p_manifest = sub.add_parser("manifest")
    p_manifest.add_argument("--input", required=True)
    p_manifest.add_argument("--json", required=True)
    p_manifest.add_argument("--limit", type=int, default=0)
    p_manifest.add_argument("--sleep", type=float, default=0.3)
    p_manifest.set_defaults(func=cmd_manifest)
    p_snapshot = sub.add_parser("snapshot")
    p_snapshot.add_argument("--input", required=True)
    p_snapshot.add_argument("--root", required=True)
    p_snapshot.add_argument("--state", required=True)
    p_snapshot.add_argument("--limit", type=int, default=0)
    p_snapshot.set_defaults(func=cmd_snapshot)
    p_verify = sub.add_parser("verify")
    p_verify.add_argument("--readme", required=True)
    p_verify.add_argument("--root", required=True)
    p_verify.add_argument("--state", required=True)
    p_verify.add_argument("--json", required=True)
    p_verify.set_defaults(func=cmd_verify)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())