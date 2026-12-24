#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Structured update log CLI: sync README blocks and inspect content diffs since a git ref."""

from __future__ import annotations

import argparse
import datetime as dt
import subprocess
import sys
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
GUIDE_DIR = REPO_ROOT / "guide"
GUIDE_SRC = GUIDE_DIR / "src"
START_MARKER = "<!-- UPDATES:START -->"
END_MARKER = "<!-- UPDATES:END -->"

if str(GUIDE_SRC) not in sys.path:
    sys.path.insert(0, str(GUIDE_SRC))

from loader import load_content

KIND_ZH = {
    "Status change": "状态变更",
    "New risk": "新增风险",
    "New evidence": "新增实证",
    "New source": "新增出处",
    "Structure": "结构调整",
    "Design": "视觉迭代",
    "Release": "版本发布",
}


def _render_block(updates: list[dict], lang: str) -> str:
    items = updates[:6]
    if lang == "en":
        lines = [
            START_MARKER,
            "| Date | Type | Summary |",
            "| :--- | :--- | :--- |",
        ]
        for u in items:
            summary = u["summary_en"] or u["summary"]
            lines.append(f"| `{u['date']}` | {u['kind']} | {summary} |")
        lines.append("")
        lines.append("See the full changelog on [`rai.putongren.org/about/#updates`](https://rai.putongren.org/about/#updates) (source: [`guide/content/updates.yaml`](guide/content/updates.yaml)).")
        lines.append(END_MARKER)
    else:
        lines = [
            START_MARKER,
            "| 日期 | 类型 | 摘要 |",
            "| :--- | :--- | :--- |",
        ]
        for u in items:
            lines.append(f"| `{u['date']}` | {KIND_ZH.get(u['kind'], u['kind'])} | {u['summary']} |")
        lines.append("")
        lines.append("完整记录见 [`rai.putongren.org/about/#updates`](https://rai.putongren.org/about/#updates)（唯一数据源：[`guide/content/updates.yaml`](guide/content/updates.yaml)）。")
        lines.append(END_MARKER)
    return "\n".join(lines)


def _replace_marker_block(text: str, replacement: str, filename: str) -> str:
    if START_MARKER not in text or END_MARKER not in text:
        raise ValueError(f"{filename} is missing {START_MARKER} / {END_MARKER} markers")
    start = text.index(START_MARKER)
    end = text.index(END_MARKER) + len(END_MARKER)
    if start >= end:
        raise ValueError(f"{filename} has malformed update markers")
    return text[:start] + replacement + text[end:]


def cmd_sync_readme() -> int:
    store = load_content(GUIDE_DIR, use_cache=False)
    targets = [
        (REPO_ROOT / "README.md", "en"),
        (REPO_ROOT / "README_CN.md", "zh"),
    ]
    for path, lang in targets:
        old = path.read_text(encoding="utf-8")
        new = _replace_marker_block(old, _render_block(store.updates, lang), path.name)
        path.write_text(new, encoding="utf-8")
        print(f"Synced {path.name} ({min(len(store.updates), 6)} entries).")
    return 0


def cmd_check_readme() -> int:
    store = load_content(GUIDE_DIR, use_cache=False)
    targets = [
        (REPO_ROOT / "README.md", "en"),
        (REPO_ROOT / "README_CN.md", "zh"),
    ]
    for path, lang in targets:
        text = path.read_text(encoding="utf-8")
        expected = _render_block(store.updates, lang)
        if START_MARKER not in text or END_MARKER not in text:
            print(f"ERROR: {path.name} missing update markers", file=sys.stderr)
            return 1
        start = text.index(START_MARKER)
        end = text.index(END_MARKER) + len(END_MARKER)
        actual = text[start:end]
        if actual != expected:
            print(
                f"ERROR: {path.name} updates block is out of sync with guide/content/updates.yaml. "
                "Run `npm run updates:sync`.",
                file=sys.stderr,
            )
            return 1
    print(f"README updates sync PASSED ({len(store.updates)} entries in updates.yaml).")
    return 0


def _git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=REPO_ROOT, capture_output=True, text=True)


def cmd_since(git_ref: str) -> int:
    store = load_content(GUIDE_DIR, use_cache=False)
    verify_ref = _git("rev-parse", "--verify", git_ref)
    if verify_ref.returncode != 0:
        print(f"ERROR: invalid git ref {git_ref!r}", file=sys.stderr)
        return 1

    ls_risks = _git("ls-tree", "-r", "--name-only", git_ref, "guide/content/risks")
    old_risk_files = [l.strip() for l in ls_risks.stdout.splitlines() if l.strip().endswith(".yaml")]
    if not old_risk_files:
        print(
            f"Note: {git_ref} predates guide/content/risks/ (pre-P2 layout). "
            f"Current working tree has {len(store.risks)} risk units and {len(store.sources)} cited sources."
        )
        return 0

    old_risks: dict[str, dict] = {}
    for rel in old_risk_files:
        show = _git("show", f"{git_ref}:{rel}")
        if show.returncode == 0:
            data = yaml.safe_load(show.stdout)
            if isinstance(data, dict) and "id" in data:
                old_risks[data["id"]] = data

    cur_risks = store.risks_by_id
    added_risks = sorted(set(cur_risks) - set(old_risks))
    removed_risks = sorted(set(old_risks) - set(cur_risks))
    level_changes = []
    status_changes = []
    for rid in sorted(set(cur_risks) & set(old_risks)):
        if cur_risks[rid].get("level") != old_risks[rid].get("level"):
            level_changes.append((rid, old_risks[rid].get("level"), cur_risks[rid].get("level")))
        if cur_risks[rid].get("status") != old_risks[rid].get("status"):
            status_changes.append((rid, old_risks[rid].get("status"), cur_risks[rid].get("status")))

    old_sources_keys: set[str] = set()
    show_src = _git("show", f"{git_ref}:guide/content/evidence/sources.yaml")
    if show_src.returncode == 0:
        src_data = yaml.safe_load(show_src.stdout)
        if isinstance(src_data, dict) and isinstance(src_data.get("sources"), dict):
            old_sources_keys = set(src_data["sources"])
    cur_sources_keys = set(store.sources)
    added_refs = sorted(cur_sources_keys - old_sources_keys)
    removed_refs = sorted(old_sources_keys - cur_sources_keys)

    print(f"=== Changes since {git_ref} ===")
    print(f"Risks: +{len(added_risks)} / -{len(removed_risks)} / level changes: {len(level_changes)} / status changes: {len(status_changes)}")
    if added_risks:
        print("  Added risks:", ", ".join(added_risks))
    if removed_risks:
        print("  Removed risks:", ", ".join(removed_risks))
    for rid, old_v, new_v in level_changes:
        print(f"  Level changed: {rid} ({old_v} -> {new_v})")
    for rid, old_v, new_v in status_changes:
        print(f"  Status changed: {rid} ({old_v} -> {new_v})")
    print(f"Sources: +{len(added_refs)} / -{len(removed_refs)}")
    if added_refs:
        print("  Added refs:", ", ".join(added_refs))
    if removed_refs:
        print("  Removed refs:", ", ".join(removed_refs))

    today = dt.date.today().isoformat()
    sample_kind = "New risk" if added_risks else ("New evidence" if added_refs else ("Status change" if level_changes or status_changes else "Structure"))
    skeleton = {
        "date": today,
        "kind": sample_kind,
        "summary": "（在此填写简洁中文更新摘要）",
        "summary_en": "(Concise English summary for README.md)",
        "entities": [f"risk:{r}" for r in added_risks[:3]] or ["page:about"],
        "refs": added_refs[:5],
    }
    print("\n--- Suggested updates.yaml entry ---")
    print(yaml.safe_dump([skeleton], allow_unicode=True, sort_keys=False).rstrip())
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Manage guide/content/updates.yaml README sync and git diff summaries.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--sync-readme", action="store_true", help="Update README.md and README_CN.md update blocks.")
    group.add_argument("--check-readme", action="store_true", help="Verify README.md and README_CN.md match updates.yaml.")
    group.add_argument("--since", metavar="GIT_REF", help="Summarize risk/source changes since GIT_REF.")
    args = parser.parse_args()

    if args.sync_readme:
        return cmd_sync_readme()
    if args.check_readme:
        return cmd_check_readme()
    return cmd_since(args.since)


if __name__ == "__main__":
    raise SystemExit(main())
