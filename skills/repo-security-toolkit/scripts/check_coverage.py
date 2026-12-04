#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aggregate repo learning coverage into a Markdown report."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path


def force_utf8() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def slugify(text: str) -> str:
    text = re.sub(r"[^\w\u4e00-\u9fff-]+", "-", text.strip(), flags=re.UNICODE)
    return text.strip("-")


def main() -> int:
    force_utf8()
    parser = argparse.ArgumentParser()
    parser.add_argument("--repos", required=True)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--snapshot", required=True)
    parser.add_argument("--knowledge", required=True)
    parser.add_argument("--evidence", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    repos_data = read_json(Path(args.repos))
    category_rows = repos_data.get("category_rows", [])
    unique = sorted({row["repo"] for row in category_rows})
    manifest = {row.get("repo"): row for row in read_jsonl(Path(args.manifest))}
    snapshot = {row.get("repo"): row for row in read_jsonl(Path(args.snapshot))}
    evidence_dir = Path(args.evidence)
    knowledge_dir = Path(args.knowledge)
    evidence_text = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in evidence_dir.glob("*.txt")) if evidence_dir.exists() else ""
    verified_repos = set(re.findall(r"repo=([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)", evidence_text))
    evidence_slugs = {slugify(p.stem) for p in evidence_dir.glob("*.txt")} if evidence_dir.exists() else set()

    counts = Counter()
    rows = []
    for repo in unique:
        m = manifest.get(repo, {})
        s = snapshot.get(repo, {})
        doc_status = m.get("exit_code", 0)
        snapshot_status = s.get("status", "not_snapshotted")
        if repo in verified_repos:
            status = "已实测验证"
        elif doc_status == 0 and snapshot_status in {"cloned", "exists"}:
            status = "文档/源码分析"
        elif doc_status == 0:
            status = "元数据可用"
        else:
            status = "不可访问或采集失败"
        counts[status] += 1
        rows.append((repo, category_rows, m, s, status))

    by_category: dict[str, dict[str, int]] = {}
    for row in category_rows:
        repo = row["repo"]
        cat = row["category"]
        status = next((r[4] for r in rows if r[0] == repo), "未处理")
        by_category.setdefault(cat, Counter())[status] += 1

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# 仓库学习覆盖率报告",
        "",
        f"- 唯一仓库：{len(unique)}",
        f"- 分类条目：{len(category_rows)}",
        f"- 元数据记录：{len(manifest)}",
        f"- 快照记录：{len(snapshot)}",
        f"- 知识文件：{len(list(knowledge_dir.glob('*.md'))) if knowledge_dir.exists() else 0}",
        f"- 实测证据文件：{len(evidence_slugs)}",
        "",
        "## 总体覆盖",
        "",
        "| 状态 | 数量 |",
        "|---|---:|",
    ]
    for status, count in counts.most_common():
        lines.append(f"| {status} | {count} |")
    lines += ["", "## 分类覆盖", "", "| 分类 | 状态分布 |", "|---|---|"]
    for cat, counter in sorted(by_category.items()):
        dist = "，".join(f"{k}={v}" for k, v in counter.most_common())
        lines.append(f"| {cat} | {dist} |")
    lines += ["", "## 明细", "", "| 仓库 | 分类 | 元数据 | 快照 | 状态 |", "|---|---|---|---|---|"]
    for repo in unique:
        cat = next((r["category"] for r in category_rows if r["repo"] == repo), "")
        m = manifest.get(repo, {})
        s = snapshot.get(repo, {})
        status = next((r[4] for r in rows if r[0] == repo), "未处理")
        lines.append(f"| {repo} | {cat} | {m.get('exit_code', 'missing')} | {s.get('status', 'missing')} | {status} |")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("PASS: coverage report=" + str(out))
    print(json.dumps({"unique_repos": len(unique), "manifest": len(manifest), "snapshot": len(snapshot), "counts": dict(counts)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())