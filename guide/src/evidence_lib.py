# -*- coding: utf-8 -*-
"""Central Evidence Library (/evidence/): full citations, source URLs, and expandable machine-generated briefs."""
from html import escape
from pathlib import Path
from knowledge import refs
from evidence_meta import CATS, CAT_META, ref_details
from citations import collect_citations, direct_backlinks
from layout import head, page, link, row


def _used_by():
    return direct_backlinks(collect_citations())


def build():
    assert set(refs) == set(ref_details), 'refs and ref_details mismatch'
    back = _used_by()
    by_cat = {cid: [] for cid, _ in CATS}
    for k in refs:
        cat = ref_details[k]['cat']
        by_cat[cat].append(k)

    filters = f'<button data-filter="all" aria-pressed="true">全部 <b>{len(refs)}</b></button>' + ''.join(
        f'<button data-filter="{c["id"]}" aria-pressed="false">{c["filter_label"]} <b>{len(by_cat[c["id"]])}</b></button>'
        for c in CAT_META
    )
    intro = '按来源类型查找研究、判决与产品文档。摘要由机器生成，引用时请核对原文。'
    tools = f"""<aside class="library-nav"><div class="label">来源分类</div>{filters}
    {link('scope','如何判断证据强弱 →','method')}</aside>"""
    search = f"""<div class="lib-find"><input type="search" id="find-source" aria-label="搜索证据库" placeholder="搜索作者、标题、关键词或 DOI"><button id="clear-source">重置</button></div>
    <div class="lib-info"><span id="lib-count" role="status">全部 {len(refs)} 条</span><button id="lib-open">展开全部摘要</button></div>"""
    sections = []
    search_parts = []
    for c in CAT_META:
        cid = c['id']
        cname = c.get('heading_override') or c['name']
        keys = by_cat[cid]
        if not keys:
            continue
        cards = []
        for k in keys:
            label, url, loc = refs[k]
            meta = ref_details[k]
            cit = escape(meta['citation'])
            brief = escape(meta['brief'])
            cited = ''.join(link(tkey, escape(tlabel) + ' →') for tkey, tlabel in back[k])
            search_parts.append(f'{label} {meta["citation"]} {meta["brief"]}')
            cards.append(f"""<article class="ev-entry" id="src-{k}">
                <div class="source-meta"><span>{escape(loc)}</span><button data-source="{k}">复制链接</button></div>
                <h3>{escape(label)}</h3>
                <p class="ev-citation">{cit}</p>
                <div class="source-actions"><a href="{escape(url)}" target="_blank" rel="noopener noreferrer">查看原文 ↗</a><button data-bib>复制引文</button></div>
                <details class="fold brief"><summary>机器生成摘要</summary><div class="fold-body"><p>{brief}</p><small>实验条件、数据与适用范围请核对原文。</small></div></details>
                {('<div class="ev-backlinks">指南引用处　'+cited+'</div>') if cited else ''}
                </article>""")
        sections.append(f'<div data-category="{cid}"><h2 id="cat-{cid}">{cname} <small>{len(keys)} 条</small></h2><div class="ev-lib-list">' + ''.join(cards) + '</div></div>')
    body = (
        '<div id="evidence-top">' + head('EVIDENCE LIBRARY　 /　 研究与出处', '证据与文献库', intro) + '</div>'
        + '<div class="library-layout">'
        + tools
        + '<div class="lib-main">'
        + search
        + ''.join(sections)
        + '<a class="up" href="#evidence-top">回到分类与搜索 ↑</a>'
        + row('benchmarks', '查看模型与智能体测评')
        + '</div></div>'
    )
    page('evidence', '全站依据与文献库', body, 4, '证据库 文献 原始链接 机器摘要 ' + ' '.join(search_parts))
