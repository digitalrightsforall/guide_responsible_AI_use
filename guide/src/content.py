# -*- coding: utf-8 -*-
"""Content entities derived dynamically from guide/content/."""
from pathlib import Path
from loader import load_content, zh_num

_store = load_content(Path(__file__).resolve().parent.parent)
_theme_idx = {ch["id"]: idx for idx, ch in enumerate(_store.chapters)}

streams = [ch["stream_name"] for ch in _store.chapters]

cases = [
    (
        sc["id"],
        sc["title"],
        sc["subtitle"],
        sc["question"],
        [(ch["label"], ch["verdict"], ch["summary"]) for ch in sc["choices"]],
        list(sc["steps"]),
        list(sc["related_risks"]),
        sc["product"],
    )
    for sc in _store.scenarios
]

focus_map = {
    sc["id"]: [ch["focus_risk"] for ch in sc["choices"]]
    for sc in _store.scenarios
}

units = [
    (
        r["id"],
        _theme_idx[r["theme"]],
        r["title"],
        r["related_risks"][0] if r["related_risks"] else r["id"],
    )
    for r in _store.risks
]

products = [
    (t["id"], t["title"], t["subtitle"], t["advice"])
    for t in _store.tools
]

unit_by_slug = {u[0]: u for u in units}
case_by_slug = {c[0]: c for c in cases}
product_by_slug = {p[0]: p for p in products}
