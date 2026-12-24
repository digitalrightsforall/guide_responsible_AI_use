# -*- coding: utf-8 -*-
import re
from pathlib import Path

from benchmarks import embedded as render_benchmarks
from brand import ENGLISH, NAME, QUESTIONS, SUBTITLE, THEMES
from knowledge import refs, unit_docs
from layout import cases, feed, head, link, page, related, row, section, streams, titles, unit_by_slug, units
from loader import load_content, zh_num
from plates import mechanism
from practice import exercise, practice
from registry import ContentRegistry
from relations import RelationGraph
from stream_guides import stream_guides
import markdown as md_lib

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

# Map each risk slug to the chapter & beat where it first appears (if any)
_beat_origin: dict[str, tuple[int, dict]] = {}
for f_idx, ch in enumerate(_store.chapters):
    for b in ch["beats"]:
        for rs in b["related_risks"]:
            _beat_origin.setdefault(rs, (f_idx, b))


def pager(k):
    p = order.index(k)
    prev = order[p - 1] if p else "contents"
    nex = order[p + 1] if p + 1 < len(order) else "finish"
    return (
        f'<div class="read-progress">顺序阅读　{p+1} / {len(order)}<progress value="{p+1}" max="{len(order)}" aria-label="全书阅读位置"></progress>'
        + (link("contents", "全书目录") if p else "")
        + '</div><div class="flip">'
        + link(prev, "← 上一页<small>" + titles.get(prev, "全书目录") + "</small>")
        + link(nex, "下一页 →<small>" + titles.get(nex, "读完了，做一次自查") + "</small>")
        + "</div>"
    )


def book():
    practice()
    total_chapters = len(_store.chapters)
    ch_cards_html = "".join(
        link(
            "chapter-" + str(i + 1),
            f'<div><div class="label">{i + 1:02d}　/　{s} · {len(groups[i])} 节</div><h3>{THEMES[i]}</h3><small>{QUESTIONS[i]}</small></div><b>→</b>',
            "card",
        )
        for i, s in enumerate(streams)
    )
    page(
        "index",
        SUBTITLE,
        f'''<div class="hero"><div class="wrap"><div class="label"><span lang="en">{ENGLISH}</span></div><h1>安全、<wbr>负责任地使用 AI<span>。</span></h1><p>让 AI 知道多少，相信它多少，又让它做多少？<br>从对话问答、长文摘要到自动代办，了解 AI 的局限，知道何时该自己接手。</p>{link('chapter-1', '从第一章开始读　 →', 'cta')}{link('contents', '全书目录　→', 'under')}</div></div><div class="wrap scenes"><div class="line"><h2>从你的问题出发</h2></div><div class="routes">{link('scenarios', icon_card(0) + '<div><div class="label">按场景探索</div><h3>你想用 AI 做什么？</h3><small>6 个日常场景，无需上传文件或填写个人信息</small></div><b>→</b>', 'card')}{link('explore', icon_card(1) + '<div><div class="label">按风险探索</div><h3>你最担心发生什么？</h3><small>从隐私泄露、误信回答或操作失控开始排查</small></div><b>→</b>', 'card')}</div><div class="line shelf"><h2>全书{zh_num(total_chapters)}章</h2></div><div class="grid">{ch_cards_html}</div></div>''',
        0,
    )

    toc = head(
        "CONTENTS",
        "全书目录",
        f"{zh_num(total_chapters)}章，{zh_num(len(units))}个风险专题。从大模型回答到智能体代办，看看系统在哪一步容易出错，可能影响谁，你能做什么。",
    )
    explore = head("01 / 02　　按风险探索", "你最担心发生什么？", "先选一种担心，再找和眼前情况最接近的迹象。")

    for f, ch in enumerate(_store.chapters):
        ck = "chapter-" + str(f + 1)
        g = groups[f]
        q = "concern-" + str(f + 1)
        sg = stream_guides[f]
        all_theme_risks = [u[0] for u in units if u[1] == f]
        toc += '<div class="section-line"><h2>' + titles[ck] + "</h2>" + link(ck, "阅读本章导读 →") + '</div><p class="toc-theme">' + streams[f] + "　/　" + QUESTIONS[f] + "</p>" + related(all_theme_risks)

        jump = "".join(
            f'<a href="#{b["id"]}"><b>{n:02d}</b>{b["short_title"]} ↓</a>'
            for n, b in enumerate(ch["beats"], 1)
        )
        overview = f'<div class="overview"><div><strong>本章路线　·　约 {ch["reading_minutes"]} 分钟</strong><div class="jump">{jump}</div></div><img src="art/{ch["illustration"]}" width="900" height="600" alt="{ch["illustration_alt"]}"></div>'

        beats_html = ""
        for beat in ch["beats"]:
            deep_cards = "".join(
                row(
                    rs,
                    unit_by_slug[rs][2],
                    f'{unit_docs[rs]["context"]} · {unit_docs[rs]["level"]}风险 · 看证据和做法',
                )
                for rs in beat["related_risks"]
            )
            beats_html += f'''<div class="beat" id="{beat['id']}"><div class="beat-kicker">{beat["kicker"]}</div><h3>{beat["title"]}</h3><p>{beat["scene"]}</p><p>{beat["insight"]}</p><div class="beat-move"><strong>这一步怎么做：</strong>{beat["move"]}</div>{deep_cards}<a class="up" href="#route">返回本章路线 ↑</a></div>'''

        takeaway_li = "".join(f"<li>{item}</li>" for item in sg["takeaways"])
        takeaway_html = f'<div class="takeaway"><h3>{sg["takeaway_title"]}</h3><ul>{takeaway_li}</ul></div>'
        guide_body = (
            head(titles[ck] + "　/　" + streams[f], QUESTIONS[f])
            + '<div id="route">'
            + overview
            + "</div>"
            + '<p class="intro">'
            + sg["lead"]
            + "</p>"
            + section("读这篇前，先想一想", ch["ask"], "go")
            + "<h2>"
            + ch["beats_heading"]
            + "</h2>"
            + beats_html
            + takeaway_html
            + section("个人的边界与平台责任", sg["boundary"], "platform")
            + exercise(f)
            + pager(ck)
            + (
                link("chapter-" + str(f + 2), "跳过本章专题，读下一章导读 →", "skip-section")
                if f + 1 < total_chapters
                else link("finish", "跳过本章专题，回顾全书 →", "skip-section")
            )
        )
        guide_search = " ".join(
            [ch["story_title"], ch["story"], sg["lead"], sg["boundary"]]
            + [b["title"] + " " + b["scene"] + " " + b["insight"] + " " + b["move"] for b in ch["beats"]]
        )
        page(ck, THEMES[f] + " · " + QUESTIONS[f], guide_body, 5, streams[f] + " " + guide_search)

    for eg in _store.explore_groups:
        theme_idx = next(i for i, ch in enumerate(_store.chapters) if ch["id"] == eg["theme"])
        explore += row(eg["id"], eg["fear"], eg["hint"])
        page(
            eg["id"],
            eg["fear"],
            head("02 / 02　　" + streams[theme_idx], "你遇到了哪种情况？")
            + "".join(row(opt["target_risk"], opt["question"]) for opt in eg["options"])
            + link("explore", "← 换一种担心", "back"),
            2,
        )

    page("contents", "全书目录", toc, 5)
    page("explore", "按风险探索", explore + link("atlas", "直接查看全部风险　→", "back"), 2)

    finish_meta = _store.pages["finish"]
    grid_cards = "".join(
        f'<div class="watch-card"><strong>{c["title"]}</strong><small>{c["desc"]}</small></div>'
        for c in finish_meta["decision_grid"]
    )
    pocket_li = "".join(
        f'<li><strong>{p["title"]}</strong>{p["body"]}</li>'
        for p in finish_meta["pocket_card"]
    )
    finish_grid = format_inline_refs(
        '<h2>打开 AI 之前，先决定“要不要用”（四格判断）</h2>'
        f'<div class="watch-grid">{grid_cards}</div>'
        '<div class="takeaway pocket"><div class="label">人机分寸指北　/　随身卡</div><h3>用 AI 前，记住这五件事</h3><button id="print-card">打印或存为 PDF</button>'
        f"<ul>{pocket_li}</ul></div>",
        finish_meta["references"],
        "finish",
    )
    finish_prompts = "".join(
        row(sp["scenario"], sp["prompt"], "用一个场景练习")
        for sp in finish_meta["scenario_prompts"]
    )
    page(
        "finish",
        finish_meta["title"],
        head("人机分寸指北　/　全书回顾", "下一次打开 AI 之前", "先判断这件事适不适合交给 AI，再在操作前回答三个问题。")
        + finish_grid
        + finish_prompts
        + link("contents", "← 返回全书目录", "back"),
        5,
    )


def icon_card(i):
    from layout import icon

    return icon(i)


def cite(z):
    name, url, loc = refs[z]
    return (
        '<div class="cite-group">'
        + link("evidence#src-" + z, f"{name} · 查看引文与摘要 →", "cite")
        + f'<a class="cite-ext" href="{url}" target="_blank" rel="noopener noreferrer" title="在新标签页查看原始来源">原始链接 ↗<small>{loc}</small></a>'
        + "</div>"
    )


def format_inline_refs(text, ref_keys, slug):
    idx_map = {k: str(idx + 1) for idx, k in enumerate(ref_keys)}

    def repl(m):
        k = m.group(1)
        if k in refs:
            n = idx_map.get(k, k)
            label = refs[k][0]
            return f'<sup><a href="evidence.html#src-{k}" title="在证据库查看引文与摘要：{label}">[{n}]</a></sup>'
        return m.group(0)

    # Protect <code>...</code> and <pre>...</pre> spans from inline citation expansion (ADR-10)
    parts = re.split(r"(<pre\b[^>]*>.*?</pre>|<code>.*?</code>)", text, flags=re.S)
    for idx in range(0, len(parts), 2):
        parts[idx] = re.sub(r"\[([a-z0-9_]+)\]", repl, parts[idx])
    return "".join(parts)


def render_custom_entities():
    for ent in _registry.custom_entities():
        if ent.status in ("draft", "retired"):
            continue
        meta = ent.payload
        col = meta["collection"]
        rkey = f"{ent.type}-{ent.id}"
        ref_keys = meta.get("references", [])
        rel_risks = meta.get("related_risks", [])
        html_body = md_lib.markdown(meta["body_md"], extensions=["fenced_code", "tables"])
        html_body = format_inline_refs(html_body, ref_keys, rkey)
        ref_items = "".join(f'<div id="ref-{rkey}-{rk}"><small>[{idx + 1}] <strong>{refs[rk][0]}</strong></small>{cite(rk)}</div>' for idx, rk in enumerate(ref_keys))
        refs_block = f'<details class="fold" id="refs"><summary>全部参考出处与核验链接（{len(ref_keys)} 条）</summary><div class="fold-body">{ref_items}</div></details>' if ref_keys else ""
        rel_block = f'<h2>相关风险</h2>{related(rel_risks)}' if rel_risks else ""
        body = (
            head(col["section_title"], ent.title, ent.summary)
            + html_body
            + rel_block
            + refs_block
        )
        nav_group = meta.get("nav_group", col.get("nav_group", 5))
        page(rkey, ent.title, body, nav_group, ent.summary + " " + " ".join(ent.search_aliases))


def risk(slug):
    slug, f, t, rel_slug = unit_by_slug[slug]
    doc = unit_docs[slug]
    ref_keys = doc["refs"]
    mode_key, mode_label = doc["defense_mode"]
    badge_cls = "def-badge" + ("" if mode_key == "speedbump" else " " + mode_key)
    in_spine = slug in order

    if slug in groups[f]:
        pos_label = str(groups[f].index(slug) + 1).zfill(2)
    else:
        pos_label = "收录"

    origin_info = _beat_origin.get(slug)
    if origin_info is not None:
        ch_idx, beat = origin_info
        crumb_prefix = link(f"chapter-{ch_idx + 1}#{beat['id']}", "← " + titles[f"chapter-{ch_idx + 1}"])
        back_to_guide = link(f"chapter-{ch_idx + 1}#{beat['id']}", "← 回到导读中的这一段", "back")
    else:
        crumb_prefix = link(f"stream{f}", "← " + streams[f])
        back_to_guide = link(f"stream{f}", "← 查看本主题风险图谱", "back")

    top = head(crumb_prefix + "　 /　 " + pos_label, t)
    summary = f'''<div class="summary" data-level="{doc['level']}"><div class="sum-head"><div class="label">先看结论　 /　{doc["context"]}</div><span class="{badge_cls}">{mode_label}</span></div><p>{doc["summary"]}</p><div class="facts"><div><small>风险等级</small><strong class="sev{doc["level"]}">{doc["level"]}</strong></div><div><small>能否彻底解决？</small><strong>{doc["control"]}</strong></div></div><div class="do">核心解决方法　{doc["first"]}</div></div>'''

    mental_li = "".join(f"<li>{item}</li>" for item in doc["compare"][0])
    sys_li = "".join(f"<li>{item}</li>" for item in doc["compare"][1])
    compare_html = f'<div class="compare"><div class="compare-col"><h4>你可能以为</h4><ul>{mental_li}</ul></div><div class="compare-col sys"><h4>工具可能怎样处理</h4><ul>{sys_li}</ul></div></div>'

    mech_html = '<ul class="prose-list">' + "".join(f"<li>{format_inline_refs(m, ref_keys, slug)}</li>" for m in doc["mechanism"]) + "</ul>"

    mirror_html = ""
    if "mirror" in doc:
        m = doc["mirror"]
        mirror_html = f'''<div class="mirror"><div class="mirror-cap">{m["caption"]}</div><div class="mirror-q"><strong>用户提问：</strong>{m["prompt"]}</div><div class="mirror-pair"><div class="stop"><strong>⛔ 风险回复</strong>{m["dark"]}<small>{m["dark_note"]}</small></div><div class="go"><strong>✓ 守住边界回复</strong>{m["healthy"]}<small>{m["healthy_note"]}</small></div></div></div>'''

    part1 = '<h2 id="mechanism">一、风险是怎样发生的？</h2>' + compare_html + mechanism(slug) + mech_html + mirror_html

    ev_cards = ""
    for label, kind_cls, desc, rkey in doc["evidence"]:
        name, url, loc = refs[rkey]
        ev_link = link("evidence#src-" + rkey, f"{name} · 证据库引文与摘要 →", "cite")
        ext_link = f'<a class="cite-ext" href="{url}" target="_blank" rel="noopener noreferrer" title="在新标签页查看原始来源">原始链接 ↗</a>'
        ev_cards += f'<div class="ev-item"><div class="ev-top"><span class="ev-title">{label}</span><span class="ev-kind {kind_cls}">{loc}</span></div><p>{format_inline_refs(desc, ref_keys, slug)}</p><div class="cite-group">{ev_link}{ext_link}</div></div>'
    part2 = '<h2 id="cases">二、风险依据</h2><div class="ev-list">' + ev_cards + "</div>"

    part3 = render_benchmarks(doc.get("benchmarks", [])) or '<p class="no-data">本节尚无可直接比较的模型测评数据。</p>'

    sol_cards = "".join(
        f'<div class="sol-item"><h4>✓ {stitle}</h4><p>{format_inline_refs(sdesc, ref_keys, slug)}</p></div>'
        for stitle, sdesc in doc["empirical_solutions"]
    )
    ineff_html = section("容易忽略的限制", format_inline_refs(doc["ineffective_note"], ref_keys, slug), "check") if doc.get("ineffective_note") else ""

    prompt_html = ""
    if "prompt" in doc:
        ptitle, ptext = doc["prompt"]
        prompt_html = f'<div class="prompt-box"><strong>{ptitle}</strong><code>{ptext}</code></div>'

    wisdom_li = "".join(f"<li>{w}</li>" for w in doc["wisdom"])
    wisdom_html = f'<div class="wisdom"><h3>B. 实践经验与民间智慧</h3><p class="w-note">说明：以下做法来自一线实践总结与社区经验，尚未经过统一的对照实验验证，供日常使用参考。</p><ul>{wisdom_li}</ul>{prompt_html}</div>'

    skills_html = ""
    if doc["skills"]:
        sli = "".join(f"<li><code>{sid}</code>：{sdesc}</li>" for sid, sdesc in doc["skills"])
        skills_html = f'<details class="fold"><summary>进阶工具减速带 · 供使用编程/桌面智能体的读者选用（{len(doc["skills"])} 项规范清单）</summary><div class="fold-body"><ul class="skill-list">{sli}</ul><p><small>仅使用网页或手机 App 的读者无需安装上述进阶工具，按上方“A”和“B”操作即可。</small></p></div></details>'

    hard_text = doc["hard_stop"].replace("[健康与情绪危机硬停机]", link("wellbeing", "健康、物理安全与心理危机硬停机")) if doc.get("hard_stop") else ""
    hard_html = section("什么时候必须立即停手？", format_inline_refs(hard_text, ref_keys, slug), "stop") if hard_text else ""
    plat_html = section("个人的边界与平台责任", format_inline_refs(doc["platform"], ref_keys, slug), "platform")
    part4 = (
        ('<h2 id="actions">四、解决方法与经验建议</h2>' if doc.get("benchmarks") else '<h2 id="actions">三、解决方法与经验建议</h2>')
        + "<h3>A. 结合研究、规范和产品机制的建议</h3>"
        + '<div class="sol-list">'
        + sol_cards
        + "</div>"
        + ineff_html
        + wisdom_html
        + skills_html
        + hard_html
        + plat_html
    )

    ref_items = "".join(f'<div id="ref-{slug}-{rkey}"><small>[{idx + 1}] <strong>{refs[rkey][0]}</strong></small>{cite(rkey)}</div>' for idx, rkey in enumerate(ref_keys))
    refs_folded = f'<details class="fold" id="refs"><summary>全部参考出处与核验链接（{len(ref_keys)} 条）</summary><div class="fold-body">{ref_items}</div></details>'
    refs_full = '<h2 id="references">全部参考出处与核验链接</h2>' + ref_items

    meta = '<small>资料核对于 2026-12-20 · 等级对应本情境判断，不代表发生概率。' + link("scope", "查看评定方法 →", "under") + "</small>"
    jumps = [("mechanism", "风险机制"), ("cases", "证据与依据")] + ([("benchmarks", "模型差异")] if doc.get("benchmarks") else [])

    def shortcuts(items):
        return '<div class="jump local">' + "".join(f'<a href="#{target}">{text} ↓</a>' for target, text in items) + "</div>"

    evidence_body = part1 + part2 + part3 + part4

    show_related_row = (
        rel_slug
        and rel_slug != slug
        and ((not in_spine) or (rel_slug not in order) or abs(order.index(rel_slug) - order.index(slug)) > 1)
    )

    inbound_custom = []
    custom_edges = _graph.inbound(f"risk:{slug}", {"related_risk"})
    by_col = {}
    for edge in custom_edges:
        src_ent = _registry.entities.get(edge.source)
        if src_ent and src_ent.type in _registry.custom_types() and src_ent.status == "public":
            by_col.setdefault(src_ent.type, []).append(src_ent)
    for ctype, ents in by_col.items():
        sec_title = _registry.types[ctype].section_title or "延伸阅读"
        inbound_custom.append(f"<h2>{sec_title}</h2>" + "".join(row(f"{e.type}-{e.id}", e.title, e.summary) for e in ents))
    inbound_custom_html = "".join(inbound_custom)

    body = (
        top
        + summary
        + meta
        + shortcuts(jumps + [("actions", "解决方法"), ("refs", "参考出处")])
        + row(slug + "-evidence", "查看独立证据页", f"{len(ref_keys)} 条出处，可单独分享")
        + evidence_body
        + refs_folded
        + '<a class="up" href="#main">回到结论 ↑</a>'
        + "<h2>把方法用到生活中</h2>"
        + "".join(row(c[0], c[1]) for c in cases if slug in c[6])
        + inbound_custom_html
        + (row(rel_slug, "关联问题 · " + unit_by_slug[rel_slug][2]) if show_related_row else "")
        + back_to_guide
        + (exercise(f) if (groups[f] and slug == groups[f][-1]) else "")
        + (pager(slug) if in_spine else "")
        + feed(slug)
    )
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
    page(slug, t, body, 2, search_blob)

    ev_intro = f'本页收录 {len(doc["evidence"])} 项依据、{len(ref_keys)} 条参考出处。先读研究或事件记录，再核对原文及其适用范围。'
    ev_body = (
        head("资料核查　 /　" + streams[f], t, ev_intro)
        + shortcuts([("cases", "证据与依据")] + jumps[2:] + [("mechanism", "风险机制"), ("references", "全部出处")])
        + part2.replace(">二、", ">")
        + part3.replace(">三、", ">")
        + part1.replace(">一、", ">")
        + section(
            "这些证据能回答什么、不能回答什么？",
            "本页只覆盖列明的一手来源、裁判状态与测试条件。"
            + (
                "基准数字反映特定任务配置下的表现，不能直接预测个人日常使用中的发生概率，也不可跨任务横向排名。"
                if doc.get("benchmarks")
                else "本节没有可直接横向对比的模型基准打分；指引和理论可以解释需要考虑的边界，不能用来估计发生率。"
            ),
        )
        + refs_full
        + meta
        + row(slug, "返回风险指南正文")
    )
    page(slug + "-evidence", "证据 · " + t, ev_body, 2, " ".join(refs[r][0] for r in ref_keys))


def scope():
    page(
        "scope",
        "等级与证据说明",
        head("METHOD", "风险有多大，证据怎么读？", "我们按使用场景评估后果和可恢复性。等级是编辑判断，不是发生概率，也不是对某款工具的评分。")
        + section("为什么同时谈安全和责任？", "同一份 AI 摘要把“待讨论”写成“已同意”，你可能据此安排错工作，客户也可能把它当成承诺。前者提醒你防止损失，后者提醒你对发出的内容负责。平台也应让你看得见原文、改得了草稿、停得下发送。")
        + section("中 · 先核验再采纳", "主要影响判断准确性、立场表达或曝光偏好，通常还有时间复核与修正。", "check")
        + section("高 · 先限制信息与权限", "涉及个人准标识符拼图、不可轻易撤回的公开发布、他人人格权或工作区宽泛权限。", "limit")
        + section("极高 · 先停下或物理隔离", "涉及涉密/商密红线、急性健康或心理危机、自动删库或付款授权，一次失误即可能造成难以挽回的损失。", "stop")
        + section("为什么单独写“能否彻底解决”？", "“暂停发送能阻止这一次误发，却不能保证下一份摘要准确。”“删除界面记录可以减少可见内容，却无法独立验证后台覆写”。把控制边界讲清楚，比空喊小心更有用。")
        + section("怎样区分三种信息来源？", "① 风险依据严格标明来源：生效法院判决、行政处罚、安全通报、尚在审理中的诉讼争议、同行评审实验、预印本或厂商公开复盘；② 基准数据仅代表特定任务与版本，不用来给消费端产品打总分；③ 解决方法拆分为“实证/机制明确支持”与“民间智慧（未经对照实验验证）”。")
        + section("哪些时候别指望插件帮你把关？", "遇到受限制的资料或紧急危险，先停止使用。提示词和插件不能替你取得许可，也无法提供现场救援。")
        + row("secrets", unit_by_slug["secrets"][2])
        + row("wellbeing", unit_by_slug["wellbeing"][2])
        + section("核查范围 · 2026-12-20", "本版对照仓库归档论文、法院发布、行政处罚公示、安全通报与厂商官方文档编写，尚未对国内外消费端产品进行统一现场实测。")
        + row("atlas", "查看全部风险图谱"),
        4,
    )
