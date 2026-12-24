# -*- coding: utf-8 -*-
from pathlib import Path

from benchmarks import cards as bench_cards_map
from brand import QUESTIONS, SUBTITLE, THEMES
from knowledge import refs, unit_docs
from layout import icon, render_page, titles
from content import cases, streams, unit_by_slug, units
from loader import load_content, zh_num
from practice import practice
from registry import ContentRegistry
from relations import RelationGraph
from renderer import LEVEL_TO_EN, cite_data, format_inline_refs, route_href, row_data
from stream_guides import stream_guides

_store = load_content(Path(__file__).resolve().parent.parent)
_registry = ContentRegistry(_store)
_graph = RelationGraph(_store, _registry)

chapters = [
    (
        ch["story_title"],
        ch["story"],
        ch["ask"],
        eg["fear"],
        eg["hint"],
        [(opt["target_risk"], opt["question"]) for opt in eg["options"]],
    )
    for ch, eg in zip(_store.chapters, _store.explore_groups)
]

groups = _store.chapter_groups
order = _store.spine_order
for f, _ in enumerate(_store.chapters):
    ck = "chapter-" + str(f + 1)
    titles[ck] = "第" + zh_num(f + 1) + "章 · " + THEMES[f]

_beat_origin: dict[str, tuple[int, dict]] = {}
for f_idx, ch in enumerate(_store.chapters):
    for b in ch["beats"]:
        for rs in b["related_risks"]:
            _beat_origin.setdefault(rs, (f_idx, b))


def pager_data(k):
    p = order.index(k)
    prev = order[p - 1] if p else "contents"
    nex = order[p + 1] if p + 1 < len(order) else "finish"
    return {
        "pos": p + 1,
        "total": len(order),
        "show_toc": bool(p),
        "prev_href": route_href(prev),
        "prev_title": titles.get(prev, "全书目录"),
        "next_href": route_href(nex),
        "next_title": titles.get(nex, "读完了，做一次自查"),
    }


def book():
    practice()
    total_chapters = len(_store.chapters)
    chapter_cards = [
        {
            "href": route_href(f"chapter-{i + 1}"),
            "num_label": f"{i + 1:02d}",
            "stream_name": s,
            "accent": _store.chapters[i]["accent"],
            "risk_count": len(groups[i]),
            "title": THEMES[i],
            "question": QUESTIONS[i],
        }
        for i, s in enumerate(streams)
    ]
    render_page(
        "home.html",
        "index",
        SUBTITLE,
        0,
        scenario_icon=icon(0),
        explore_icon=icon(1),
        total_chapters_zh=zh_num(total_chapters),
        chapter_cards=chapter_cards,
    )

    chapter_sections = []
    for f, ch in enumerate(_store.chapters):
        ck = f"chapter-{f + 1}"
        sg = stream_guides[f]
        all_theme_risks = [u[0] for u in units if u[1] == f]
        chapter_sections.append(
            {
                "full_title": titles[ck],
                "href": route_href(ck),
                "stream_name": streams[f],
                "question": QUESTIONS[f],
                "risk_slugs": all_theme_risks,
            }
        )

        beats_ctx = []
        for b in ch["beats"]:
            deep_rows = [
                row_data(
                    rs,
                    unit_by_slug[rs][2],
                    f'{unit_docs[rs]["context"]} · {unit_docs[rs]["level"]}风险 · 看证据和做法',
                )
                for rs in b["related_risks"]
            ]
            beats_ctx.append(
                {
                    "id": b["id"],
                    "short_title": b["short_title"],
                    "kicker": b["kicker"],
                    "title": b["title"],
                    "scene": b["scene"],
                    "insight": b["insight"],
                    "move": b["move"],
                    "deep_rows": deep_rows,
                }
            )

        ch_ctx = {
            "stream_name": streams[f],
            "question": QUESTIONS[f],
            "reading_minutes": ch["reading_minutes"],
            "illustration": ch["illustration"],
            "illustration_alt": ch["illustration_alt"],
            "lead": sg["lead"],
            "ask": ch["ask"],
            "beats_heading": ch["beats_heading"],
            "beats": beats_ctx,
            "takeaway_title": sg["takeaway_title"],
            "takeaways": sg["takeaways"],
            "boundary": sg["boundary"],
            "practice": ch["practice"],
        }
        guide_search = " ".join(
            [ch["story_title"], ch["story"], sg["lead"], sg["boundary"]]
            + [b["title"] + " " + b["scene"] + " " + b["insight"] + " " + b["move"] for b in ch["beats"]]
        )
        render_page(
            "chapter.html",
            ck,
            THEMES[f] + " · " + QUESTIONS[f],
            5,
            streams[f] + " " + guide_search,
            chapter_title=titles[ck],
            ch=ch_ctx,
            practice_key=f"practice-{f + 1}",
            pager=pager_data(ck),
            skip_href=route_href(f"chapter-{f + 2}") if f + 1 < total_chapters else route_href("finish"),
            skip_label="跳过本章专题，读下一章导读 →" if f + 1 < total_chapters else "跳过本章专题，回顾全书 →",
        )

    render_page(
        "toc.html",
        "contents",
        "全书目录",
        5,
        intro=f"{zh_num(total_chapters)}章，{zh_num(len(units))}个风险专题。从大模型回答到智能体代办，看看系统在哪一步容易出错，可能影响谁，你能做什么。",
        chapter_sections=chapter_sections,
    )

    render_page("explore.html", "explore", "按风险探索", 2, groups=_store.explore_groups)
    for eg in _store.explore_groups:
        theme_idx = next(i for i, ch in enumerate(_store.chapters) if ch["id"] == eg["theme"])
        render_page(
            "explore_group.html",
            eg["id"],
            eg["fear"],
            2,
            stream_name=streams[theme_idx],
            options=eg["options"],
        )

    finish_meta = _store.pages["finish"]
    render_page(
        "finish.html",
        "finish",
        finish_meta["title"],
        5,
        decision_grid=finish_meta["decision_grid"],
        pocket_card=finish_meta["pocket_card"],
        scenario_prompts=finish_meta["scenario_prompts"],
        references=finish_meta["references"],
    )


def render_custom_entities():
    for ent in _registry.custom_entities():
        if ent.status in ("draft", "retired"):
            continue
        meta = ent.payload
        col = meta["collection"]
        rkey = f"{ent.type}-{ent.id}"
        ref_keys = meta.get("references", [])
        rel_risks = meta.get("related_risks", [])
        nav_group = meta.get("nav_group", col.get("nav_group", 5))
        render_page(
            "custom_entity.html",
            rkey,
            ent.title,
            nav_group,
            ent.summary + " " + " ".join(ent.search_aliases),
            section_title=col["section_title"],
            title=ent.title,
            summary=ent.summary,
            body_md=meta["body_md"],
            references=ref_keys,
            related_risks=rel_risks,
            ref_items=[cite_data(rk) for rk in ref_keys],
            route_key=rkey,
        )


def risk(slug):
    slug, f, t, rel_slug = unit_by_slug[slug]
    doc = unit_docs[slug]
    ref_keys = doc["refs"]
    mode_key, _ = doc["defense_mode"]
    badge_cls = "def-badge" + ("" if mode_key == "speedbump" else " " + mode_key)
    in_spine = slug in order

    pos_label = str(groups[f].index(slug) + 1).zfill(2) if slug in groups[f] else "收录"
    origin_info = _beat_origin.get(slug)
    if origin_info is not None:
        ch_idx, beat = origin_info
        crumb_prefix = f'<a href="{route_href(f"chapter-{ch_idx + 1}#{beat["id"]}")}">← {titles[f"chapter-{ch_idx + 1}"]}</a>'
        back_href = route_href(f"chapter-{ch_idx + 1}#{beat['id']}")
        back_label = "← 回到导读中的这一段"
    else:
        crumb_prefix = f'<a href="{route_href(f"stream{f}")}">← {streams[f]}</a>'
        back_href = route_href(f"stream{f}")
        back_label = "← 查看本主题风险图谱"

    diag_id = doc.get("mechanism_diagram")
    diag = _store.mechanisms.get(diag_id) if diag_id else None

    ev_items = [
        {
            "label": label,
            "kind": kind_cls,
            "loc": refs[rkey][2],
            "desc": desc,
            "ref": rkey,
            "name": refs[rkey][0],
            "url": refs[rkey][1],
        }
        for label, kind_cls, desc, rkey in doc["evidence"]
    ]
    bench_cards = [bench_cards_map[b["ref"]] for b in doc.get("benchmarks", [])]
    ref_items = [cite_data(rk) for rk in ref_keys]

    hard_stop_html = None
    if doc.get("hard_stop"):
        wb_link = f'<a href="{route_href("wellbeing")}">健康、物理安全与心理危机硬停机</a>'
        hard_stop_html = format_inline_refs(doc["hard_stop"].replace("[健康与情绪危机硬停机]", wb_link), ref_keys)

    jumps = [("mechanism", "风险机制"), ("cases", "证据与依据")] + ([("benchmarks", "模型差异")] if bench_cards else [])

    show_related_row = (
        rel_slug
        and rel_slug != slug
        and ((not in_spine) or (rel_slug not in order) or abs(order.index(rel_slug) - order.index(slug)) > 1)
    )
    related_row = {"key": rel_slug, "title": "关联问题 · " + unit_by_slug[rel_slug][2]} if show_related_row else None

    inbound_custom = []
    by_col = {}
    for edge in _graph.inbound(f"risk:{slug}", {"related_risk"}):
        src_ent = _registry.entities.get(edge.source)
        if src_ent and src_ent.type in _registry.custom_types() and src_ent.status == "public":
            by_col.setdefault(src_ent.type, []).append(src_ent)
    for ctype, ents in by_col.items():
        inbound_custom.append(
            {
                "section_title": _registry.types[ctype].section_title or "延伸阅读",
                "items": [{"key": f"{e.type}-{e.id}", "title": e.title, "summary": e.summary} for e in ents],
            }
        )

    matched_scenarios = [{"id": c[0], "title": c[1]} for c in cases if slug in c[6]]
    ch_practice = _store.chapters[f]["practice"]

    search_blob = " ".join(
        [
            doc["context"],
            doc["summary"],
            doc["first"],
            doc["platform"],
            " ".join(doc["compare"][0]),
            " ".join(doc["compare"][1]),
            " ".join(doc["mechanism"]),
            " ".join(doc["wisdom"]),
            " ".join(e[2] for e in doc["evidence"]),
            str(doc.get("benchmarks", "")),
        ]
    )

    render_page(
        "risk.html",
        slug,
        t,
        2,
        search_blob,
        has_benchmarks=bool(bench_cards),
        slug=slug,
        title=t,
        top_label=crumb_prefix + "　 /　 " + pos_label,
        doc=doc,
        severity_code=LEVEL_TO_EN.get(doc["level"], doc["level"]),
        badge_cls=badge_cls,
        shortcuts=jumps + [("actions", "解决方法"), ("refs", "参考出处")],
        ref_keys=ref_keys,
        diag=diag,
        ev_items=ev_items,
        bench_cards=bench_cards,
        hard_stop_html=hard_stop_html,
        ref_items=ref_items,
        matched_scenarios=matched_scenarios,
        inbound_custom=inbound_custom,
        related_row=related_row,
        back_href=back_href,
        back_label=back_label,
        is_last_in_chapter=bool(groups[f] and slug == groups[f][-1]),
        practice_key=f"practice-{f + 1}",
        practice_title=ch_practice["title"],
        pager=pager_data(slug) if in_spine else None,
    )

    ev_intro = f'本页收录 {len(doc["evidence"])} 项依据、{len(ref_keys)} 条参考出处。先读研究或事件记录，再核对原文及其适用范围。'
    scope_note = (
        "本页只覆盖列明的一手来源、裁判状态与测试条件。"
        + (
            "基准数字反映特定任务配置下的表现，不能直接预测个人日常使用中的发生概率，也不可跨任务横向排名。"
            if bench_cards
            else "本节没有可直接横向对比的模型基准打分；指引和理论可以解释需要考虑的边界，不能用来估计发生率。"
        )
    )
    render_page(
        "risk_evidence.html",
        slug + "-evidence",
        "证据 · " + t,
        2,
        " ".join(refs[r][0] for r in ref_keys),
        has_benchmarks=bool(bench_cards),
        slug=slug,
        stream_name=streams[f],
        title=t,
        ev_intro=ev_intro,
        shortcuts=[("cases", "证据与依据")] + jumps[2:] + [("mechanism", "风险机制"), ("references", "全部出处")],
        ev_items=ev_items,
        bench_cards=bench_cards,
        doc=doc,
        diag=diag,
        ref_keys=ref_keys,
        ref_items=ref_items,
        scope_note=scope_note,
    )


def scope():
    render_page(
        "scope.html",
        "scope",
        "等级与证据说明",
        4,
        secrets_title=unit_by_slug["secrets"][2],
        wellbeing_title=unit_by_slug["wellbeing"][2],
    )
