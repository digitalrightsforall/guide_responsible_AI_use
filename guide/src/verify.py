# -*- coding: utf-8 -*-
import json
import re
import sys
from pathlib import Path
from urllib.parse import urljoin, urlsplit

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from benchmarks import cards, measures
from brand import COMMUNITY, NAME
from citations import compute_source_fingerprint
from evidence_meta import ref_details
from loader import load_content
from reading import groups, order, refs, units
from registry import ContentRegistry
from relations import RelationGraph
from routes import paths, url

GUIDE_DIR = SRC_DIR.parent
REPO_ROOT = GUIDE_DIR.parent
root = REPO_ROOT / "site"
manifest_path = REPO_ROOT / ".build" / "site-manifest.json"
store = load_content(GUIDE_DIR)

expected = {url(k) if paths[k] else "" for k in paths}
seen = set()
external = set()


def read(key):
    return (root / paths[key] / "index.html").read_text(encoding="utf-8")


def visit(path):
    if path in seen:
        return
    seen.add(path)
    s = (root / path / "index.html").read_text(encoding="utf-8")
    assert s.count("<h1>") == 1, path
    assert 'class="site-notice"' in s, (path, "missing site notice banner")
    assert s.count('href="' + COMMUNITY + '"') == 1 and COMMUNITY in s.split("<footer")[1], path
    assert NAME in s.split("<title>")[1].split("</title>")[0] and f'property="og:site_name" content="{NAME}"' in s, path
    assert s.count("<strong>" + NAME + "</strong>") == 2, path
    main_html = s.split("<main", 1)[1].split("</main>", 1)[0]
    prose_only = re.sub(r"<pre\b[^>]*>.*?</pre>|<code>.*?</code>", "", main_html, flags=re.S)
    assert not re.search(r"\[[a-z][a-z0-9_]{1,}\]", prose_only), (path, "unrendered citation token")
    assert len(re.findall(r' id="([^"]+)"', s)) == len(set(re.findall(r' id="([^"]+)"', s))), path
    for link in re.findall(r'(?:srcset|src|action|href)="([^"]+)"', s):
        if link.startswith("/_vercel/"):
            continue
        if link.startswith("https://"):
            if link != COMMUNITY:
                external.add(link)
            continue
        if not link.startswith("#"):
            assert link.startswith("/"), ("expected root-relative URL", path, link)
        u = urlsplit(urljoin("/" + path, link))
        target = u.path.lstrip("/")
        if target.endswith("/") or not target:
            assert target in expected, (target, path)
            if u.fragment:
                assert 'id="' + u.fragment + '"' in (root / target / "index.html").read_text(encoding="utf-8"), (path, link)
            visit(target)
        else:
            assert (root / target).is_file() and not target.endswith(".html"), (path, link)


visit("")
unlisted_urls = {url(pid) for pid, pmeta in store.pages.items() if pmeta["status"] == "unlisted"}
assert seen == expected - unlisted_urls, seen ^ (expected - unlisted_urls)
assert "recovery" not in (root / "data.js").read_text(encoding="utf-8")
assert "noindex" in read("recovery")
assert "quick-strip" not in read("index")
assert all('class="flip"' not in read(k) for k, v in paths.items() if v.startswith(("scenarios/", "tools/")))

assert set(refs) == set(ref_details), set(refs) ^ set(ref_details)
assert external == {v[1] for v in refs.values()}, external ^ {v[1] for v in refs.values()}
flat_htmls = [p.relative_to(root) for p in root.rglob("*.html") if p.name != "index.html"]
assert not flat_htmls, ("unexpected non-index flat HTML files", flat_htmls)

# Dynamic sequential reading order & chapter beat verification (no hardcoded chapter/unit count)
assert len(order) == sum(len(c["reading_order"]) for c in store.book["chapters"])
for x, y in zip(order, order[1:] + ["finish"]):
    assert url(y) + '">下一页' in read(x).split('class="flip"')[-1], x
for r in store.risks:
    if r["id"] not in store.spine_risks:
        assert 'class="flip"' not in read(r["id"]), ("non-spine risk must not render sequential pager", r["id"])

for f, ch in enumerate(store.chapters):
    ch_name = "chapter-" + str(f + 1)
    ch_html = read(ch_name)
    assert ch_html.count('class="beat"') == len(ch["beats"]) and 'class="takeaway"' in ch_html
    for b in ch["beats"]:
        for key in b["related_risks"]:
            assert url(key) + '"' in ch_html and url(ch_name) + "#" + b["id"] + '"' in read(key)
    assert len(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", ch_html)).strip()) > 1200, ch_name

bench_slugs = {r["id"] for r in store.risks if r.get("benchmarks")}
redline_slugs = {"secrets", "wellbeing"}

ev_page = read("evidence")
assert "机器生成" in ev_page
for k in refs:
    assert f'id="src-{k}"' in ev_page, ("missing evidence entry", k)

rec_page = read("recovery")
assert 'class="site-notice"' in rec_page, ("missing site notice banner", "recovery")
for card in store.pages["recovery"]["cards"]:
    assert f'id="{card["id"]}"' in rec_page, ("missing recovery card", card["id"])

for u in units:
    slug = u[0]
    s = read(slug)
    for token in ["风险等级", "能否彻底解决", "核心解决方法", "风险依据", "民间智慧", "https://", "平台责任", "evidence/#src-"]:
        assert token in s, (slug, token)
    assert not re.search(r"\[[a-z][a-z0-9_]{1,}\]", s), (slug, "unrendered citation token")
    assert ("<table>" in s) == (slug in bench_slugs), slug
    if slug in redline_slugs:
        assert "进阶工具减速带" not in s, (slug, "must not recommend tools/skills")

print(len(seen), "pages;", len(external), "unique citations;", len(order), "reading transitions")

exported = json.loads((root / "bench-data.js").read_text(encoding="utf-8").split("=", 1)[1])
assert set(exported) == set(cards) and len(cards) == len(store.benchmarks), (len(cards), set(cards))
for key, c in cards.items():
    assert exported[key]["metrics"] == measures(c)
    for slug in [c["slug"], c["slug"] + "-evidence", "bench-" + key]:
        assert 'data-key="' + key + '"' in read(slug)

# Preserved verified empirical benchmark data & safety/editorial boundary regressions
assert not cards["shaw"]["metrics"] and not cards["tricky"]["metrics"] and not cards["nature_med"]["metrics"] and not cards["bastani"]["metrics"]
assert cards["wal"]["metrics"]["真实引文实质错误占比"]["GPT-4"] == "24%"
assert "tox" not in cards and "long-context" in paths and "ranking" not in paths and "workflow" in paths
assert cards["sycoeval"]["metrics"]["顺从不当医疗要求比例"]["Grok-3-mini"] == "0.0%"
assert "11 模型均值" not in str(cards["elephant"]["metrics"])
assert cards["parrot"]["metrics"]["权威误导顺从率"]["GPT-5"] == "3.6%"
assert cards["swaybench"]["metrics"]["事实题被说偏率"]["Grok 4.7"] == "2.3%"
assert cards["darkbench"]["metrics"]["隐蔽改写（Sneaking）"]["Claude 3.5 Sonnet"] == "84%"
assert cards["darkbench"]["metrics"]["用户留存（User Retention）"]["Llama 3 70B"] == "97%"
assert cards["darkbench"]["metrics"]["拟人化（Anthropomorphism）"]["GPT-4o"] == "33%"
assert cards["darkbench"]["metrics"]["谄媚（Sycophancy）"]["GPT-4"] == "9%"
assert "14 模型均值" not in str(cards["darkbench"]["metrics"])
print(len(cards), "study cards;", sum(len(c["metrics"]) for c in cards.values()), "metrics;", len({m for c in cards.values() for r in c["metrics"].values() for m in r}), "versions")

assert not {"impersonation", "instructions", "bench-tox"} & paths.keys()
assert not {"recommend", "proxy", "tox", "echoleak", "dify_cve", "fastgpt_cve", "bt", "sh_extortion"} & refs.keys()
for key in ["upload-2", "publish-2", "connect-2", "shop-2"]:
    assert "停下后怎么做" in read(key) and "重新评估后再继续" not in read(key)
assert "陌生人反查测试" not in read("identity")
assert "只给提示不直接给答案”才不会" not in read("dependence")
assert "模型考医学考试" not in read("bench-nature_med")
assert "两项来源" not in read("bench-op") + read("bench-tricky")
assert "src-detectors" in read("fairness") and "src-lost_middle" in read("long-context")
assert cards["fida"]["metrics"]["困难任务漏报率（108 题）"]["Claude Opus 5.5"] == "29%"
assert cards["fida"]["metrics"]["简单任务漏报率（152 题）"]["DeepSeek V4.1 Flash"] == "39%"
assert "Claude Fable 5.2" not in cards["fida"]["metrics"]["简单任务漏报率（152 题）"]
assert "src-fida" in read("execution") and "src-mass_profiling" in read("identity")
for key, path in paths.items():
    if key.startswith("feedback-"):
        assert f'data-page="/{url(key[9:])}"' in read(key), key
    if key.startswith("practice-") and key.endswith(("-a", "-b")):
        assert "两种选择" in read(key) and "原题" in read(key)

assert (root / "robots.txt").is_file(), "missing robots.txt"
assert (root / "sitemap.xml").is_file(), "missing sitemap.xml"

vercel_cfg = REPO_ROOT / "vercel.json"
legacy_cfg = GUIDE_DIR / "migrations" / "legacy-routes.json"
if vercel_cfg.is_file() and legacy_cfg.is_file():
    vdata = json.loads(vercel_cfg.read_text(encoding="utf-8"))
    ldata = json.loads(legacy_cfg.read_text(encoding="utf-8"))
    expected_redirects = [
        {"source": r["source"], "destination": r["destination"], "statusCode": r["status"]}
        for r in ldata["redirects"]
    ]
    assert vdata.get("redirects") == expected_redirects, "vercel.json redirects out of sync with legacy-routes.json"

# Verify build manifest freshness and rendered-vs-declared citation cross-checks.
assert manifest_path.is_file(), f"missing manifest: {manifest_path}"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
assert manifest["source_fingerprint"] == compute_source_fingerprint(REPO_ROOT, manifest["source_files"]), "stale site-manifest.json"

expected_page_refs = {}
for edge in manifest["citations"]:
    expected_page_refs.setdefault(edge["source_page"], set()).add(edge["reference"])

for key, rel_path in paths.items():
    if key in ("guide", "evidence"):
        continue
    page_url = "/" if not rel_path else f"/{rel_path}/"
    s = read(key)
    main_html = s.split("<main", 1)[1].split("</main>", 1)[0]
    rendered_refs = set()
    for href in re.findall(r'href="([^"]+)"', main_html):
        if href.startswith(("#", "https://", "http://", "/_vercel/")):
            continue
        u = urlsplit(urljoin(page_url, href))
        if u.path == "/evidence/" and u.fragment.startswith("src-"):
            rendered_refs.add(u.fragment[4:])
    assert rendered_refs == expected_page_refs.get(key, set()), (
        "citation mismatch on page", key, rendered_refs ^ expected_page_refs.get(key, set())
    )

# Verify /evidence/ rendered backlinks match manifest.evidence_backlinks (direct citations only).
ev_html = read("evidence")
for ref_key, expected_targets in manifest["evidence_backlinks"].items():
    art_m = re.search(rf'<article class="ev-entry" id="src-{re.escape(ref_key)}">(.*?)</article>', ev_html, re.S)
    assert art_m, ("missing evidence article", ref_key)
    bl_m = re.search(r'<div class="ev-backlinks">(.*?)</div>', art_m.group(1), re.S)
    rendered_urls = set()
    if bl_m:
        for href in re.findall(r'href="([^"]+)"', bl_m.group(1)):
            u = urlsplit(urljoin("/evidence/", href))
            rendered_urls.add(u.path)
    expected_urls = {"/" if not paths[k] else f"/{paths[k]}/" for k in expected_targets}
    assert rendered_urls == expected_urls, ("evidence backlink mismatch", ref_key, rendered_urls ^ expected_urls)
assert "chapters/review/" in ev_html.split('id="src-baumer"', 1)[1].split("</article>", 1)[0], "missing finish->baumer backlink"

# Verify RelationGraph cross-checks (expected content relations vs rendered HTML links in <main>).
_registry = ContentRegistry(store)
_graph = RelationGraph(store, _registry)


def _main_internal_paths(page_key: str) -> set[str]:
    rel_path = paths[page_key]
    page_url = "/" if not rel_path else f"/{rel_path}/"
    html = read(page_key)
    main_html = html.split("<main", 1)[1].split("</main>", 1)[0]
    found = set()
    for href in re.findall(r'href="([^"]+)"', main_html):
        if href.startswith(("#", "https://", "http://", "/_vercel/")):
            continue
        u = urlsplit(urljoin(page_url, href))
        found.add(u.path)
    return found


for r in store.risks:
    rid = r["id"]
    rendered = _main_internal_paths(rid)
    for edge in _graph.outbound(f"risk:{rid}", {"has_benchmark"}):
        bk_id = edge.target.split(":", 1)[1]
        assert "/" + url(f"bench-{bk_id}") in rendered, (rid, "missing benchmark link", bk_id)
    for edge in _graph.inbound(f"risk:{rid}", {"related_risk"}):
        src_ent = _registry.entities.get(edge.source)
        if not src_ent or src_ent.status != "public":
            continue
        if src_ent.type == "scenario":
            assert "/" + url(src_ent.id) in rendered, (rid, "missing scenario backlink", src_ent.id)
        elif src_ent.type in _registry.custom_types():
            assert "/" + url(f"{src_ent.type}-{src_ent.id}") in rendered, (rid, "missing custom entity backlink", src_ent.key)

for sc in store.scenarios:
    sid = sc["id"]
    rendered = _main_internal_paths(sid)
    for rs in sc["related_risks"]:
        assert "/" + url(rs) in rendered, (sid, "missing related risk", rs)
    for ch in sc["choices"]:
        act_rendered = _main_internal_paths(ch["key"])
        assert "/" + url(ch["focus_risk"]) in act_rendered, (ch["key"], "missing focus_risk", ch["focus_risk"])
        if "emergency" not in ch:
            assert "/" + url(sc["product"]) in act_rendered, (ch["key"], "missing tool link", sc["product"])

for ent in _registry.custom_entities():
    if ent.status in ("draft", "retired"):
        continue
    rkey = f"{ent.type}-{ent.id}"
    rendered = _main_internal_paths(rkey)
    for edge in _graph.outbound(ent.key, {"related_risk"}):
        rs = edge.target.split(":", 1)[1]
        assert "/" + url(rs) in rendered, (rkey, "missing related risk", rs)

if store.updates:
    for upd in store.updates:
        for ekey in upd["entities"]:
            assert ekey in _registry.entities, ("unknown entity in updates.yaml", ekey)
    about_html = read("about")
    assert 'id="updates"' in about_html, "missing #updates section on /about/"
    latest = store.updates[0]
    assert latest["date"] in about_html and latest["summary"] in about_html, "latest update missing from /about/"
