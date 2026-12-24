# -*- coding: utf-8 -*-
"""Illustrated navigation and reflowable, text-first explanatory figures."""
from pathlib import Path
from loader import load_content

_store = load_content(Path(__file__).resolve().parent.parent)


def chapter_image(n):
    ch = _store.chapters[n]
    return f'<img class="plate" src="art/{ch["plate"]}" width="760" height="232" alt="{ch["plate_alt"]}">'


def scene_image(slug, alt=''):
    return f'<img class="scene-art" src="art/{slug}.svg" width="460" height="232" alt="{alt}">'


def scene_head(slug, i, header):
    sc = _store.scenarios_by_id[slug]
    return f'<div class="decision"><div>{header}</div>{scene_image(slug, sc["scene_alt"])}</div>'


def mechanism(slug):
    risk = _store.risks_by_id.get(slug)
    diag_id = risk.get("mechanism_diagram") if risk else None
    if not diag_id or diag_id not in _store.mechanisms:
        return ""
    diag = _store.mechanisms[diag_id]
    lines = "".join(
        f'<div class="lane {"conditional" if r["conditional"] else ""}"><div><b>{r["source"]}</b><span>{r["action"]}</span><b>{r["outcome"]}</b></div><p>{r["note"]}</p></div>'
        for r in diag["rows"]
    )
    return (
        f'<figure class="mechanism"><figcaption><small>{diag["intro"]}</small><strong>{diag["title"]}</strong></figcaption>'
        f'{lines}<div class="legend"><span>直接路径</span><span>取决于条件</span><span>个人可介入</span></div>'
        f'<p>{diag["note"]}</p></figure>'
    )
