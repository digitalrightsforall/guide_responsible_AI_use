# coding: utf-8
import json
import shutil
import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent
GUIDE_DIR = SRC_DIR.parent
REPO_ROOT = GUIDE_DIR.parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

OUT_DIR = REPO_ROOT / "site"
if OUT_DIR.exists():
    shutil.rmtree(OUT_DIR)
shutil.copytree(GUIDE_DIR / "assets", OUT_DIR)

from brand import QUESTIONS, THEMES
from citations import write_manifest
from content import cases, product_by_slug, products, streams, unit_by_slug, units
from knowledge import unit_docs
from layout import entries, out, render_page
from loader import load_content
from reading import book, render_custom_entities, risk, scope
from registry import ContentRegistry
from renderer import cite_data, format_inline_refs, route_href
from routes import canonical_url, paths, publish
from theme import emit_theme_assets

_store = load_content(GUIDE_DIR)

scenario_cards = [{"id": sc["id"], "title": sc["title"], "subtitle": sc["subtitle"], "href": route_href(sc["id"])} for sc in _store.scenarios]
render_page("scenarios.html", "scenarios", "生活场景", 1, label="生活场景　 /　 1 选活动　 2 看情况", title="你想用 AI 做什么？", intro="选一件准备做的事，再回答一个问题，就能看到行动建议。无需上传文件或填写个人信息。", scenario_cards=scenario_cards)
render_page("scenarios.html", "guide", "生活场景", 1, index=False, label="生活场景", title="你想用 AI 做什么？", intro="选择活动，再回答一个问题。", scenario_cards=scenario_cards)

book()

for sc in _store.scenarios:
    k = sc["id"]
    t = sc["title"]
    d = sc["subtitle"]
    risk_slugs = sc["related_risks"]
    tool = _store.tools_by_id[sc["product"]]
    render_page("scenario.html", k, t, 1, d, sc=sc)

    choices_raw = [(ch["label"], ch["verdict"], ch["summary"]) for ch in sc["choices"]]
    for j, ch in enumerate(sc["choices"]):
        a, b, c = ch["label"], ch["verdict"], ch["summary"]
        focus_slug = ch["focus_risk"]
        route_risks = [focus_slug] + [s for s in risk_slugs if s != focus_slug]
        verdict_cls = ["go", "check", "limit", "stop"][["继续", "核验", "限制", "停止"].index(b)]
        step_pairs = [(act["title"], act["body"]) for act in ch["actions"]] if "actions" in ch else list(zip(["开始前", "使用中", "结束后"], sc["steps"]))
        plat_html = ch.get("custom_platform") or format_inline_refs(unit_docs[focus_slug]["platform"], unit_docs[focus_slug]["refs"])
        stop_note = "" if (j == 2 or k == "verify" or "custom_platform" in ch) else (choices_raw[2][0] + "。" + choices_raw[2][2])
        render_page(
            "action.html",
            ch["key"],
            t + " · " + a,
            1,
            c,
            sc=sc,
            ch=ch,
            verdict_cls=verdict_cls,
            step_pairs=step_pairs,
            stop_note=stop_note,
            plat_html=plat_html,
            tool=tool,
            route_risks=route_risks,
        )

num_chapters = len(_store.chapters)
for f in range(-1, num_chapters):
    tabs = [
        {
            "label": z,
            "active": f == j - 1,
            "href": route_href("atlas" if j == 0 else f"stream{j - 1}"),
        }
        for j, z in enumerate(["全部"] + streams)
    ]
    theme_sections = [
        {
            "theme": theme,
            "show_heading": f < 0,
            "chapter_href": route_href(f"chapter-{j + 1}"),
            "risk_slugs": [u[0] for u in units if u[1] == j],
        }
        for j, theme in enumerate(streams)
        if f in (-1, j)
    ]
    top_row = (
        {"key": "explore", "title": "从我的担心开始排查", "sub": "回答两个问题，找到相关风险"}
        if f < 0
        else {"key": f"chapter-{f + 1}", "title": "阅读本章导读", "sub": streams[f]}
    )
    render_page(
        "atlas.html",
        "atlas" if f < 0 else f"stream{f}",
        "风险图谱" if f < 0 else streams[f],
        2,
        label=f"风险图谱　 /　 {len(units)} 个专题" if f < 0 else f'风险图谱　 /　 {len([u for u in units if u[1] == f])} 个专题',
        title="风险图谱" if f < 0 else streams[f],
        intro="按主题直接查阅风险，或从你的担心开始逐步排查。" if f < 0 else _store.chapters[f]["atlas_intro"],
        top_row=top_row,
        tabs=tabs,
        theme_sections=theme_sections,
    )

for slug, *_ in units:
    risk(slug)

render_custom_entities()

watch_path = GUIDE_DIR / "data" / "default-watch.json"
watch_items = json.loads(watch_path.read_text(encoding="utf-8"))
watch_dims_raw = [d for d in watch_items["dimensions"] if d["id"] != "A1"]
watch_probes_raw = [p for p in watch_items["probes"] if p["dimension"] != "A1"]
watch_dims = [
    {
        "id": d["id"],
        "name_zh": d["name_zh"],
        "probes": [p for p in watch_probes_raw if p["dimension"] == d["id"]],
        "fallback": {"D1": "查看新账号的训练设置，记录默认选项及退出路径。", "D3": "检查分享链接的默认可见范围，以及是否可以撤销。"}.get(d["id"], "此维度暂无测试条目。"),
    }
    for d in watch_dims_raw
]

render_page("products.html", "products", "产品检查", 3, tools=_store.tools)

for tool in _store.tools:
    k = tool["id"]
    matched_scenarios = [{"id": c[0], "title": c[1], "subtitle": c[2]} for c in cases if c[7] == k]
    matched_set = {s for c in cases if c[7] == k for s in c[6]}
    matched_set.update(tool.get("extra_related_risks", []))
    matched_units = [u[0] for u in units if u[0] in matched_set]
    render_page("tool.html", k, tool["title"], 3, tool["subtitle"], tool=tool, matched_scenarios=matched_scenarios, matched_units=matched_units)

rec_meta = _store.pages["recovery"]
rec_cards = [
    {
        "id": card["id"],
        "short_name": card["short_name"],
        "heading": card["title"].split(" ", 1)[1],
        "steps": card["steps"],
        "boundary": card["boundary"],
    }
    for card in rec_meta["cards"]
]
render_page("recovery.html", "recovery", rec_meta["title"], 4, rec_meta["search_extra"], index=False, cards=rec_cards)

about_meta = _store.pages["about"]
_UPDATE_KIND_META = {
    "Status change": ("status-change", "状态变更"),
    "New risk": ("new-risk", "新增风险"),
    "New evidence": ("new-evidence", "新增实证"),
    "New source": ("new-source", "新增出处"),
    "Structure": ("structure", "结构调整"),
    "Design": ("design", "视觉迭代"),
    "Release": ("release", "版本发布"),
}
_reg_for_updates = ContentRegistry(_store)
recent_updates = []
for upd in _store.updates[:8]:
    kcode, klabel = _UPDATE_KIND_META[upd["kind"]]
    links = []
    for ekey in upd["entities"]:
        if ekey == "page:about":
            continue
        ent = _reg_for_updates.entities.get(ekey)
        if ent and ent.status == "public":
            links.append({"href": ent.canonical_path, "label": ent.title})
    recent_updates.append(
        {
            "date": upd["date"],
            "kind": upd["kind"],
            "kind_code": kcode,
            "kind_label": klabel,
            "summary": upd["summary"],
            "links": links,
        }
    )
render_page(
    "about.html",
    "about",
    about_meta["title"],
    4,
    about_meta["search_extra"],
    references=about_meta["references"],
    chapter_rows=[{"key": f"chapter-{i + 1}", "title": THEMES[i], "question": QUESTIONS[i]} for i in range(len(THEMES))],
    recent_updates=recent_updates,
)
scope()
render_page("appendix.html", "appendix", "开发者与专业附录", 4, watch_dims=watch_dims)
render_page("workshops.html", "workshops", "参与共创", 4, streams_list=streams)

# Render any generic standalone Markdown pages added under guide/content/pages/*.md
_BUILTIN_PAGES = {"about", "scope", "appendix", "workshops", "recovery", "finish"}
for pid, pmeta in _store.pages.items():
    if pid in _BUILTIN_PAGES or pmeta["status"] in ("draft", "retired"):
        continue
    ref_keys = pmeta.get("references", [])
    render_page(
        "markdown_page.html",
        pid,
        pmeta["title"],
        pmeta["nav_group"],
        pmeta.get("search_extra", ""),
        index=pmeta["status"] == "public",
        label=pmeta.get("label", "指南"),
        title=pmeta["title"],
        summary=pmeta.get("summary", ""),
        body_md=pmeta["body_md"],
        references=ref_keys,
        ref_items=[cite_data(rk) for rk in ref_keys],
        route_key=pid,
    )

answers_for_feedback = [(ch["key"], sc["title"] + " · " + ch["label"]) for sc in _store.scenarios for ch in sc["choices"] if "feedback-" + ch["key"] in paths]
for item in cases + units + answers_for_feedback:
    k = item[0]
    t = item[2] if k in unit_by_slug else item[1]
    render_page(
        "feedback.html",
        "feedback-" + k,
        "反馈草稿",
        4,
        index=False,
        target_key=k,
        target_title=t,
        target_canonical=canonical_url(k),
    )

render_page("search.html", "search", "搜索指南", 0, index=False)

import benchmarks, evidence_lib

evidence_lib.build()
benchmarks.build()
emit_theme_assets(GUIDE_DIR, OUT_DIR, _store)
publish(out, entries)
write_manifest(REPO_ROOT)
