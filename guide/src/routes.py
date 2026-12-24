# -*- coding: utf-8 -*-
"""Public paths are stable even when chapters or answer options move."""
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


def publish(root, entries):
    assert len(set(paths.values())) == len(paths) - 1
    # Retired bookmarks lead to the relevant index, never to an unrelated article.
    retired = {
        "feedback-verify-2": ("scenarios/verify/urgent-request/feedback", "feedback-verify"),
        "verify-2": ("scenarios/verify/urgent-request", "verify"),
        "bench-tox": ("benchmarks/mcptox", "benchmarks"),
    }
    retired["verify-ranking"] = ("scenarios/verify/recommendations", "verify")
    retired["feedback-verify-ranking"] = ("scenarios/verify/recommendations/feedback", "feedback-verify")
    for old, theme in [("ranking", "judgment"), ("impersonation", "judgment"), ("instructions", "control")]:
        for suffix, sub in [("", ""), ("-evidence", "/evidence"), ("-feedback", "/feedback")]:
            key = "feedback-" + old if sub == "/feedback" else old + suffix
            retired[key] = (f"risks/{theme}/{old}" + sub, "stream" + str(themes.index(theme)))
    retired["library"] = ("library", "products")
    retired["incidents"] = ("incidents", "evidence")
    retired["default-check"] = ("default-check", "scenarios")
    retired["default-watch"] = ("default-watch", "products")
    retired["methodology"] = ("methodology", "scope")
    assert set(paths) == {p.stem for p in root.glob("*.html")} - (set(retired) - set(paths))
    for key, (path, target) in retired.items():
        files = [(root / path / "index.html", "../" * len(path.split("/")) + url(target))]
        if key not in paths:
            files.append((root / (key + ".html"), url(target)))
        for file, href in files:
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(
                f'<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>此页已归档</title><a href="{href}">此页已归档，查看当前目录</a><script>location.replace("{href}"+(location.protocol==="file:"?"index.html":""))</script>'
            )
    # Keep the original self-contained flat pages for file:// and old bookmarks.
    for key, path in paths.items():
        orig = root / (key + ".html")
        html = re.sub(r"`([^`<>\n]+)`", r"<code>\1</code>", orig.read_text())
        prefix = "../" * len(path.split("/")) if path else ""

        def fix(m):
            attr, value = m.groups()
            if value.startswith(("#", "https://", "http://", "/_vercel/")):
                return m[0]
            target, sep, anchor = value.partition("#")
            if target.endswith(".html"):
                target = url(target[:-5])
                if target == "./" and prefix:
                    target = ""
            return attr + '="' + prefix + target + sep + anchor + '"'

        clean = re.sub(r'(href|src|srcset|action)="([^"]+)"', fix, html)
        if key != "guide":
            dest = root / path
            dest.mkdir(parents=True, exist_ok=True)
            (dest / "index.html").write_text(clean.replace("<body ", f'<link rel="canonical" href="./"><body data-root="{prefix}" '))
        if path:
            jump = f'<link rel="canonical" href="{url(key)}"><script>if(/^https?:$/.test(location.protocol))location.replace("{url(key)}"+location.search+location.hash)</script>'
            orig.write_text(html.replace("<title>", jump + "<title>"))

    emit_search_bundle(root, entries, url, kind, _store, _registry)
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
