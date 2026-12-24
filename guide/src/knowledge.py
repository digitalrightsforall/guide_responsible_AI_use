# -*- coding: utf-8 -*-
"""Knowledge units and reference table derived dynamically from guide/content/."""
from pathlib import Path
from loader import LEVEL_TO_ZH, load_content

_store = load_content(Path(__file__).resolve().parent.parent)

refs = {
    k: (v["label"], v["url"], v["locator"])
    for k, v in _store.sources.items()
}

unit_docs = {}
for r in _store.risks:
    doc = {
        "context": r["context"],
        "level": LEVEL_TO_ZH[r["level"]],
        "defense_mode": (r["defense_mode"]["kind"], r["defense_mode"]["label"]),
        "summary": r["summary"],
        "control": r["control"],
        "first": r["first"],
        "compare": (list(r["compare"]["mental"]), list(r["compare"]["system"])),
        "mechanism": list(r["mechanism"]),
        "evidence": [(e["label"], e["kind"], e["desc"], e["ref"]) for e in r["evidence"]],
        "empirical_solutions": [(s["title"], s["desc"]) for s in r["empirical_solutions"]],
        "wisdom": list(r["wisdom"]),
        "skills": [(s["id"], s["desc"]) for s in r.get("skills", [])],
        "platform": r["platform"],
        "refs": list(r["references"]),
        "related_risks": list(r["related_risks"]),
    }
    if "ineffective_note" in r:
        doc["ineffective_note"] = r["ineffective_note"]
    if "mirror" in r:
        doc["mirror"] = dict(r["mirror"])
    if "prompt" in r:
        doc["prompt"] = (r["prompt"]["title"], r["prompt"]["text"])
    if "hard_stop" in r:
        doc["hard_stop"] = r["hard_stop"]
    if "mechanism_diagram" in r:
        doc["mechanism_diagram"] = r["mechanism_diagram"]
    if "benchmarks" in r:
        doc["benchmarks"] = [
            {
                "ref": bk,
                "title": _store.benchmarks_by_id[bk]["title"],
                "desc": _store.benchmarks_by_id[bk]["desc"],
                "limit": _store.benchmarks_by_id[bk]["limit"],
                "cols": list(_store.benchmarks_by_id[bk]["cols"]),
                "rows": [list(row) for row in _store.benchmarks_by_id[bk]["rows"]],
            }
            for bk in r["benchmarks"]
        ]
    unit_docs[r["id"]] = doc
