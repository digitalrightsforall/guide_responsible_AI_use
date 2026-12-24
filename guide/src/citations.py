# -*- coding: utf-8 -*-
"""Unified 3-origin citation graph (direct / transcluded / companion) and build manifest."""

from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

from benchmarks import cards
from content import units
from evidence_meta import ref_details
from knowledge import refs, unit_docs
from loader import load_content
from registry import ContentRegistry

_GUIDE_DIR = Path(__file__).resolve().parent.parent
_CORE_SRC_FILES = [
    "guide/src/loader.py",
    "guide/src/registry.py",
    "guide/src/relations.py",
    "guide/src/search.py",
    "guide/src/renderer.py",
    "guide/src/brand.py",
    "guide/src/content.py",
    "guide/src/knowledge.py",
    "guide/src/evidence_meta.py",
    "guide/src/reading.py",
    "guide/src/build.py",
    "guide/src/benchmarks.py",
    "guide/src/routes.py",
    "guide/src/citations.py",
    "guide/src/theme.py",
    "guide/content/tokens.json",
]


def _fingerprint_files(guide_dir: Path | None = None) -> list[str]:
    gdir = guide_dir or _GUIDE_DIR
    store = load_content(gdir)
    repo_root = gdir.parent
    tpl_files = [
        str(p.relative_to(repo_root).as_posix())
        for p in (gdir / "templates").rglob("*.html")
        if p.is_file()
    ]
    return sorted(set(_CORE_SRC_FILES) | set(store.content_files) | set(tpl_files))


def _extract_tokens(text: str) -> list[str]:
    seen = set()
    ordered = []
    for key in re.findall(r"\[([a-z0-9_]+)\]", text):
        if key in refs and key not in seen:
            seen.add(key)
            ordered.append(key)
    return ordered


def collect_citations(guide_dir: Path | None = None) -> list[dict]:
    """Collect all page->ref citations across direct, companion, and transcluded origins."""
    store = load_content(guide_dir or _GUIDE_DIR)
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

    # 3. Standalone guide pages declared in pages/*.md frontmatter (direct)
    for pid, pmeta in store.pages.items():
        if pmeta["status"] == "draft":
            continue
        for rkey in pmeta.get("references", []):
            add(pid, f"page:{pid}", rkey, "direct")

    # 3b. Custom collection entities (direct)
    for ce in store.custom_entities:
        if ce["status"] == "draft":
            continue
        sp = f"{ce['type']}-{ce['id']}"
        owner = f"{ce['type']}:{ce['id']}"
        for rkey in ce.get("references", []):
            add(sp, owner, rkey, "direct")

    # 4. Scenario action pages reusing risk platform prose (transcluded)
    for sc in store.scenarios:
        for ch in sc["choices"]:
            if "emergency" in ch or "custom_platform" in ch:
                continue
            focus_slug = ch["focus_risk"]
            plat_text = unit_docs[focus_slug]["platform"]
            for rkey in _extract_tokens(plat_text):
                add(ch["key"], f"risk:{focus_slug}", rkey, "transcluded")

    edges.sort(key=lambda e: (e["source_page"], e["reference"], e["origin"], e["owner_entity"]))
    return edges


def direct_backlinks(edges: list[dict] | None = None, guide_dir: Path | None = None) -> dict[str, list[tuple[str, str]]]:
    """Build /evidence/ backlink lists from direct citations only."""
    store = load_content(guide_dir or _GUIDE_DIR)
    if edges is None:
        edges = collect_citations(guide_dir)

    u_titles = {u[0]: u[2] for u in units}
    back: dict[str, list[tuple[str, str]]] = {k: [] for k in refs}

    def append_unique(rkey: str, target_page: str, label: str) -> None:
        if target_page not in [x[0] for x in back[rkey]]:
            back[rkey].append((target_page, label))

    # Preserve deterministic presentation order: risks -> benchmarks -> guide pages
    for slug, *_ in units:
        for rkey in unit_docs[slug]["refs"]:
            append_unique(rkey, slug, u_titles[slug])

    for b in store.benchmarks:
        bkey = b["id"]
        append_unique(bkey, f"bench-{bkey}", b["backlink_label"])

    registry = ContentRegistry(store)
    custom_map = {f"{e.type}-{e.id}": e.title for e in registry.custom_entities()}

    for edge in edges:
        if edge["origin"] != "direct":
            continue
        sp = edge["source_page"]
        rkey = edge["reference"]
        if sp == "about":
            append_unique(rkey, "about", "关于本项目 · 风险范围说明")
        elif sp == "finish":
            append_unique(rkey, "finish", "阅读小结 · 下一次打开 AI 之前")
        elif sp in custom_map:
            append_unique(rkey, sp, custom_map[sp])
        elif sp not in u_titles and not sp.startswith("bench-"):
            label = store.pages[sp]["title"] if sp in store.pages else sp
            append_unique(rkey, sp, label)

    return back


def compute_source_fingerprint(repo_root: Path, files: list[str] | None = None) -> str:
    h = hashlib.sha256()
    target_files = sorted(files) if files is not None else _fingerprint_files(repo_root / "guide")
    for rel in target_files:
        p = repo_root / rel
        h.update(rel.encode("utf-8"))
        h.update(b"\0")
        h.update(p.read_bytes())
        h.update(b"\0")
    return h.hexdigest()


def write_manifest(repo_root: Path) -> Path:
    guide_dir = repo_root / "guide"
    store = load_content(guide_dir)
    edges = collect_citations(guide_dir)
    back = direct_backlinks(edges, guide_dir)
    files = _fingerprint_files(guide_dir)
    registry = ContentRegistry(store)
    entities = sorted(registry.entities.keys())
    manifest = {
        "schema_version": "1.0",
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source_files": files,
        "source_fingerprint": compute_source_fingerprint(repo_root, files),
        "units": [u[0] for u in units],
        "entities": entities,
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
