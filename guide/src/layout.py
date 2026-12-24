# -*- coding: utf-8 -*-
"""Page emission wrapper backed by Jinja2 templates."""
from pathlib import Path

from brand import COMPASS, NAME
from content import cases, products, units
from renderer import render_template

REPO_ROOT = Path(__file__).resolve().parents[2]
GUIDE_DIR = Path(__file__).resolve().parent.parent
out = REPO_ROOT / "site"
out.mkdir(parents=True, exist_ok=True)
logo = COMPASS

icons = [
    '<path fill="#f6bf6c" d="M6 14h18l5 6h28v32H6z"/><g transform="rotate(-10 34 30)"><path fill="ivory" d="M17 9h34v33H17z"/><circle cx="40" cy="18" r="4" fill="#ed8757"/><path fill="#8cb5a3" d="M20 36l10-14 8 10 5-4 5 8z"/></g><path fill="#f6bf6c" d="M6 52l6-22h49l-5 22Z"/>',
    '<path fill="ivory" d="M8 8h36v46H8z"/><path d="M15 16h14M15 23h21M15 31h14M15 39h14"/><path stroke-width="8" d="M44 42l13 13"/><path stroke="#ed8757" stroke-width="4" d="M44 42l13 13"/><circle cx="36" cy="33" r="15" fill="#bcded8"/><path d="M29 33l5 5 9-10"/>',
    '<path fill="#9bc9bc" d="M24 29h34v22h-5v8l-10-8H24z"/><path fill="ivory" d="M6 10h42v30H23L11 49v-9H6z"/><path fill="#ed855b" d="M27 33C1 18 25 12 27 21 31 12 51 18 27 33Z"/>',
    '<path fill="ivory" d="M10 7h35v49H10z"/><path d="M17 17h18M17 25h13M17 34h8"/><path fill="#f4bc62" d="M22 48l3-11L50 9l9 8-26 28Z"/><path d="M25 37l8 8m11-29 8 8"/>',
    '<path fill="#a8cfc4" d="M5 16h51v35H5z"/><path d="M6 17l24 20 25-20M6 50l18-18m31 18L37 32"/><rect x="36" y="32" width="24" height="22" rx="3" fill="#f5bd66"/><path d="M41 32v-6a7 7 0 0114 0v6m-7 9v5"/>',
    '<path fill="#f3bf74" d="M12 20h45l-6 21H17Z"/><path d="M4 10h6l9 38h32"/><circle cx="24" cy="54" r="4"/><circle cx="46" cy="54" r="4"/><circle cx="44" cy="18" r="13" fill="#b8d8ca"/><path d="M38 18l5 5 8-10"/>',
]


def icon(i):
    svg_inner = icons[i] if i < len(icons) else icons[0]
    return '<svg class="pic" viewBox="0 0 66 66" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round">' + svg_inner + "</svg>"


entries = []
titles = {c[0]: c[1] for c in cases}
titles.update({u[0]: u[2] for u in units})
titles.update({p[0]: p[1] for p in products})
sequence = list(titles)
(out / "compass.svg").write_text(logo.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" color="#143f37" '), encoding="utf-8")


def render_page(template_name, k, t, n=1, extra="", index=True, has_benchmarks=False, **ctx):
    if k == "index":
        from brand import ENGLISH, MOTTO, SUBTITLE

        extra = " ".join([NAME, SUBTITLE, MOTTO, ENGLISH])
    if index:
        entries.append([k, t, extra])
    html = render_template(template_name, k, t, n, has_benchmarks=has_benchmarks, **ctx)
    (out / (k + ".html")).write_text(html, encoding="utf-8")
