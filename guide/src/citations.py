# -*- coding: utf-8 -*-
"""Unified 3-origin citation graph (direct / transcluded / companion) and build manifest."""

from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

from benchmarks import cards
from content import cases, focus_map, units
from evidence_meta import ref_details
from knowledge import refs, unit_docs
from routes import answer_key

SOURCE_FINGERPRINT_FILES = [
    "guide/src/knowledge.py",
    "guide/src/evidence_meta.py",
    "guide/src/content.py",
    "guide/src/reading.py",
    "guide/src/build.py",
    "guide/src/citations.py",
]


def _extract_tokens(text: str) -> list[str]:
    seen = set()
    ordered = []
    for key in re.findall(r"\[([a-z0-9_]+)\]", text):
        if key in refs and key not in seen:
            seen.add(key)
            ordered.append(key)
    return ordered


def collect_citations() -> list[dict]:
    """Collect all page->ref citations across direct, companion, and transcluded origins."""
    edges: list[dict] = []
    seen_edges: set[tuple[str, str, str, str]] = set()

    def add(source_page: str, owner_entity: str, reference: str, origin: str) -> None:
        assert reference in refs, (source_page, reference)
        key = (source_page, owner_entity, reference, origin)
        if key not in seen_edges:
            seen_edges.add(key)
            edges.append(
                {
                    "source_page": source_page,
                    "owner_entity": owner_entity,
                    "reference": reference,
                    "origin": origin,
                }
            )

    # 1. Risk units (direct) & companion evidence pages (companion)
    for slug, *_ in units:
        for rkey in unit_docs[slug]["refs"]:
            add(slug, f"risk:{slug}", rkey, "direct")
            add(f"{slug}-evidence", f"risk:{slug}", rkey, "companion")

    # 2. Benchmark study cards (direct)
    for bkey in cards:
        add(f"bench-{bkey}", f"benchmark:{bkey}", bkey, "direct")

    # 3. Standalone guide pages (direct)
    for rkey in ("mit_risk_paper", "mit_risk_repo"):
        add("about", "page:about", rkey, "direct")
    add("finish", "page:finish", "baumer", "direct")

    # 4. Scenario action pages reusing risk platform prose (transcluded)
    for c in cases:
        slug = c[0]
        for j, _ in enumerate(c[4]):
            if (slug, j) == ("support", 2):
                continue
            akey = answer_key(slug, j)
            if akey == "support-1":
                continue
            focus_slug = focus_map[slug][j]
            plat_text = unit_docs[focus_slug]["platform"]
            for rkey in _extract_tokens(plat_text):
                add(akey, f"risk:{focus_slug}", rkey, "transcluded")

    edges.sort(key=lambda e: (e["source_page"], e["reference"], e["origin"], e["owner_entity"]))
    return edges


def direct_backlinks(edges: list[dict] | None = None) -> dict[str, list[tuple[str, str]]]:
    """Build /evidence/ backlink lists from direct citations only."""
    if edges is None:
        edges = collect_citations()

    u_titles = {u[0]: u[2] for u in units}
    back: dict[str, list[tuple[str, str]]] = {k: [] for k in refs}

    def append_unique(rkey: str, target_page: str, label: str) -> None:
        if target_page not in [x[0] for x in back[rkey]]:
            back[rkey].append((target_page, label))

    # Preserve deterministic presentation order: risks -> benchmarks -> guide pages
    for slug, *_ in units:
        for rkey in unit_docs[slug]["refs"]:
            append_unique(rkey, slug, u_titles[slug])

    for bkey, card in cards.items():
        if bkey == "op":
            append_unique(bkey, "bench-op", "测评 · Operator 确认召回率")
        else:
            append_unique(bkey, f"bench-{bkey}", "测评 · " + card["title"])

    for edge in edges:
        if edge["origin"] != "direct":
            continue
        sp = edge["source_page"]
        rkey = edge["reference"]
        if sp == "about":
            append_unique(rkey, "about", "关于本项目 · 风险范围说明")
        elif sp == "finish":
            append_unique(rkey, "finish", "阅读小结 · 下一次打开 AI 之前")
        elif sp not in u_titles and not sp.startswith("bench-"):
            append_unique(rkey, sp, sp)

    return back


def compute_source_fingerprint(repo_root: Path, files: list[str] | None = None) -> str:
    h = hashlib.sha256()
    for rel in sorted(files or SOURCE_FINGERPRINT_FILES):
        p = repo_root / rel
        h.update(rel.encode("utf-8"))
        h.update(b"\0")
        h.update(p.read_bytes())
        h.update(b"\0")
    return h.hexdigest()


def write_manifest(repo_root: Path) -> Path:
    edges = collect_citations()
    back = direct_backlinks(edges)
    manifest = {
        "schema_version": "1.0",
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source_files": sorted(SOURCE_FINGERPRINT_FILES),
        "source_fingerprint": compute_source_fingerprint(repo_root),
        "units": [u[0] for u in units],
        "refs": {
            k: {
                "label": refs[k][0],
                "url": refs[k][1],
                "locator": refs[k][2],
                "cat": ref_details[k]["cat"],
            }
            for k in sorted(refs)
        },
        "citations": edges,
        "evidence_backlinks": {k: [page for page, _ in back[k]] for k in sorted(back)},
    }
    build_dir = repo_root / ".build"
    build_dir.mkdir(parents=True, exist_ok=True)
    out_path = build_dir / "site-manifest.json"
    out_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return out_path
