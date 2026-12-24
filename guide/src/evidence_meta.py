# -*- coding: utf-8 -*-
"""Structured citation metadata and machine-generated briefs for /evidence/."""
from pathlib import Path
from loader import load_content

_store = load_content(Path(__file__).resolve().parent.parent)

CATS = [(c["id"], c["name"]) for c in _store.evidence_categories]
CAT_META = _store.evidence_categories

ref_details = {
    k: {
        "cat": v["cat"],
        "citation": v["citation"],
        "brief": v["brief"],
    }
    for k, v in _store.sources.items()
}
