# -*- coding: utf-8 -*-
"""Public canonical routes, search bundle, sitemap, and Vercel redirect sync."""
import json
import re
from pathlib import Path

from content import cases, products, units
from loader import load_content
from registry import ContentRegistry
from search import emit_search_bundle

_store = load_content(Path(__file__).resolve().parent.parent)
_registry = ContentRegistry(_store)

themes = [ch["id"] for ch in _store.chapters]
answers = {
    sc["id"]: [ch["answer_path"] for ch in sc["choices"]]
    for sc in _store.scenarios
}


def answer_key(slug, i):
    sc = _store.scenarios_by_id.get(slug)
    if sc and i < len(sc["choices"]):
        return sc["choices"][i]["key"]
    return f"{slug}-{i}"


paths = dict(
    index="",
    contents="chapters",
    finish="chapters/review",
    guide="scenarios",
    scenarios="scenarios",
    atlas="risks",
    explore="explore",
    products="tools",
    evidence="evidence",
    recovery="recovery",
    scope="about/evidence",
    workshops="about/contribute",
    appendix="about/developers",
    search="search",
    about="about",
)
for pid, pmeta in _store.pages.items():
    if pmeta["status"] in ("public", "unlisted"):
        paths[pid] = pmeta["canonical_path"].strip("/")

for n, theme in enumerate(themes):
    paths["chapter-" + str(n + 1)] = "chapters/" + theme
    paths["stream" + str(n)] = "risks/" + theme
    paths["concern-" + str(n + 1)] = "explore/" + theme
    for suffix in ("", "-a", "-b"):
        paths["practice-" + str(n + 1) + suffix] = "chapters/" + theme + "/practice" + suffix.replace("-", "/")

for sc in _store.scenarios:
    slug = sc["id"]
    paths[slug] = "scenarios/" + slug
    for ch in sc["choices"]:
        paths[ch["key"]] = paths[slug] + "/" + ch["answer_path"]

for r in _store.risks:
    slug = r["id"]
    paths[slug] = r["canonical_path"].strip("/")
    paths[slug + "-evidence"] = paths[slug] + "/evidence"

for t in _store.tools:
    paths[t["id"]] = t["canonical_path"].strip("/")

for slug, *_ in cases + units:
    paths["feedback-" + slug] = paths[slug] + "/feedback"

for sc in _store.scenarios:
    for ch in sc["choices"]:
        if ch["has_feedback"]:
            paths["feedback-" + ch["key"]] = paths[ch["key"]] + "/feedback"

specs = {
    b["id"]: (b["path_segment"], b["label"], b["task"])
    for b in _store.benchmarks
}
paths["benchmarks"] = "benchmarks"
for key, (path_seg, _, _) in specs.items():
    paths["bench-" + key] = "benchmarks/" + path_seg

for ent in _registry.custom_entities():
    if ent.status in ("public", "unlisted"):
        paths[f"{ent.type}-{ent.id}"] = ent.canonical_path.strip("/")


def url(key):
    return paths[key] + "/" if paths[key] else "./"


def canonical_url(key):
    return "/" + paths[key] + "/" if paths[key] else "/"


def publish(root, entries):
    assert len(set(paths.values())) == len(paths) - 1
    assert set(paths) == {p.stem for p in root.glob("*.html")}

    for key, path in paths.items():
        orig = root / (key + ".html")
        raw_html = orig.read_text(encoding="utf-8")
        orig.unlink()
        if key == "guide":
            continue

        html = re.sub(r"`([^`<>\n]+)`", r"<code>\1</code>", raw_html)

        def fix(m):
            attr, value = m.groups()
            if value.startswith(("#", "https://", "http://", "/_vercel/")):
                return m[0]
            if value.startswith("/"):
                return m[0]
            target, sep, anchor = value.partition("#")
            if target.endswith(".html"):
                canon = canonical_url(target[:-5])
                return f'{attr}="{canon}{sep}{anchor}"'
            return f'{attr}="/{target}{sep}{anchor}"'

        clean = re.sub(r'(href|src|srcset|action)="([^"]+)"', fix, html)
        canon_self = canonical_url(key)
        dest = root / path if path else root
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "index.html").write_text(
            clean.replace("<body ", f'<link rel="canonical" href="{canon_self}"><body '),
            encoding="utf-8",
        )

    emit_search_bundle(root, entries, url, kind, kind_code, _store, _registry)
    base_url = "https://rai.putongren.org/"
    (root / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nDisallow: /recovery/\nSitemap: {base_url}sitemap.xml\n",
        encoding="utf-8",
    )
    sitemap_urls = []
    unlisted_keys = {pid for pid, pmeta in _store.pages.items() if pmeta["status"] == "unlisted"} | {
        f"{ent.type}-{ent.id}" for ent in _registry.custom_entities() if ent.status == "unlisted"
    } | {"recovery", "guide"}
    for k in paths:
        if k in unlisted_keys or k.startswith("feedback-"):
            continue
        loc = base_url if k == "index" else base_url + url(k)
        sitemap_urls.append(f"  <url><loc>{loc}</loc></url>")
    (root / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(sitemap_urls)
        + "\n</urlset>\n",
        encoding="utf-8",
    )


def kind(key):
    if key == "evidence" or key.endswith("-evidence"):
        return "证据"
    if key == "recovery":
        return "补救"
    if key.startswith("bench"):
        return "测评"
    if key.startswith("feedback-"):
        return "反馈"
    if key.startswith("chapter-"):
        return "导读"
    if key.startswith("practice-"):
        return "练习" if key[-1].isdigit() else "解析"
    if key in ("guide", "scenarios") or key in answers:
        return "场景"
    if key.split("-")[0] in answers:
        return "行动"
    if key in ("explore",) or key.startswith("concern-"):
        return "排查"
    if key.startswith("stream") or key == "atlas":
        return "图谱"
    if key in (u[0] for u in units):
        return "风险"
    if key in (p[0] for p in products):
        return "工具"
    for ent in _registry.custom_entities():
        if key == f"{ent.type}-{ent.id}":
            return ent.payload.get("kind_label", _registry.types[ent.type].kind_label)
    return "指南"


def kind_code(key):
    if key == "evidence" or key.endswith("-evidence"):
        return "evidence"
    if key == "recovery":
        return "recovery"
    if key.startswith("bench"):
        return "benchmark"
    if key.startswith("feedback-"):
        return "feedback"
    if key.startswith("chapter-"):
        return "chapter"
    if key.startswith("practice-"):
        return "practice" if key[-1].isdigit() else "analysis"
    if key in ("guide", "scenarios") or key in answers:
        return "scenario"
    if key.split("-")[0] in answers:
        return "action"
    if key in ("explore",) or key.startswith("concern-"):
        return "explore"
    if key.startswith("stream") or key == "atlas":
        return "atlas"
    if key in (u[0] for u in units):
        return "risk"
    if key in (p[0] for p in products):
        return "tool"
    for ent in _registry.custom_entities():
        if key == f"{ent.type}-{ent.id}":
            return ent.type
    return "guide"
