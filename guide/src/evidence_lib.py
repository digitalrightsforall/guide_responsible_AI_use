# -*- coding: utf-8 -*-
"""Central Evidence Library (/evidence/): full citations, source URLs, and expandable machine-generated briefs."""
from citations import collect_citations, direct_backlinks
from evidence_meta import CATS, CAT_META, ref_details
from knowledge import refs
from layout import render_page
from renderer import route_href


def _used_by():
    return direct_backlinks(collect_citations())


def build():
    assert set(refs) == set(ref_details), "refs and ref_details mismatch"
    back = _used_by()
    by_cat = {cid: [] for cid, _ in CATS}
    for k in refs:
        cat = ref_details[k]["cat"]
        by_cat[cat].append(k)

    filters = [
        {"id": c["id"], "label": c["filter_label"], "count": len(by_cat[c["id"]])}
        for c in CAT_META
    ]

    sections = []
    search_parts = []
    for c in CAT_META:
        cid = c["id"]
        cname = c.get("heading_override") or c["name"]
        keys = by_cat[cid]
        if not keys:
            continue
        entries_list = []
        for k in keys:
            label, url, loc = refs[k]
            meta = ref_details[k]
            search_parts.append(f'{label} {meta["citation"]} {meta["brief"]}')
            entries_list.append(
                {
                    "key": k,
                    "label": label,
                    "url": url,
                    "locator": loc,
                    "citation": meta["citation"],
                    "brief": meta["brief"],
                    "backlinks": [
                        {"href": route_href(tkey), "label": tlabel}
                        for tkey, tlabel in back[k]
                    ],
                }
            )
        sections.append({"id": cid, "name": cname, "entries": entries_list})

    render_page(
        "evidence.html",
        "evidence",
        "全站依据与文献库",
        4,
        "证据库 文献 原始链接 机器摘要 " + " ".join(search_parts),
        total_refs=len(refs),
        filters=filters,
        sections=sections,
    )
