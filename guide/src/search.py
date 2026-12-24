# -*- coding: utf-8 -*-
"""Build-time search index and search alias exporter."""

from __future__ import annotations

import json

from loader import ContentStore
from registry import ContentRegistry


def build_topic_aliases(store: ContentStore, registry: ContentRegistry) -> dict[str, str]:
    """Export route_key -> space-separated search alias string derived from content files."""
    aliases: dict[str, str] = {}
    for r in store.risks:
        words = r.get("search_aliases", [])
        if words:
            aliases[r["id"]] = " ".join(words)
    if store.evidence_search_aliases:
        aliases["evidence"] = " ".join(store.evidence_search_aliases)
    for ent in registry.custom_entities():
        if ent.search_aliases:
            aliases[f"{ent.type}-{ent.id}"] = " ".join(ent.search_aliases)
    return aliases


def emit_search_bundle(out_dir, entries, url_fn, kind_fn, kind_code_fn, store: ContentStore, registry: ContentRegistry) -> None:
    data = [
        [key, title, extra, url_fn(key), kind_fn(key), kind_code_fn(key)]
        for key, title, extra in entries
        if key != "guide"
    ]
    aliases = build_topic_aliases(store, registry)
    (out_dir / "data.js").write_text(
        "window.items="
        + json.dumps(data, ensure_ascii=False)
        + ";window.topicAliases="
        + json.dumps(aliases, ensure_ascii=False)
        + ";",
        encoding="utf-8",
    )
