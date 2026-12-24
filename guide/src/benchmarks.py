# -*- coding: utf-8 -*-
"""Derive share cards and per-model measurements from guide/content/benchmarks/."""
import json
from html import escape
from pathlib import Path

from knowledge import refs
from layout import head, link, out, page, row
from loader import load_content

_store = load_content(Path(__file__).resolve().parent.parent)

cards = {}
for b in _store.benchmarks:
    k = b["id"]
    cards[k] = {
        "key": k,
        "path": b["path_segment"],
        "label": b["label"],
        "task": b["task"],
        "slug": b["risk"],
        "source": refs[b["ref"]],
        "ref": b["ref"],
        "title": b["title"],
        "desc": b["desc"],
        "limit": b["limit"],
        "cols": list(b["cols"]),
        "rows": [list(r) for r in b["rows"]],
        "metrics": {m["label"]: dict(m["values"]) for m in b["metrics"]},
    }


def measures(c):
    return c["metrics"]


def actions(key):
    return f'<div class="bench-actions" data-key="{key}"><button type="button" data-copy>复制分享链接</button><button type="button" data-png>保存图片 ↓</button><span role="status"></span></div>'


def render(c, standalone=False):
    k = c["key"]
    heading = "" if standalone else "<h3>" + link("bench-" + k, c["title"] + " →") + "</h3>"
    name, src, note = c["source"]
    table = (
        '<div class="tbl-wrap cols-'
        + str(len(c["cols"]))
        + '" role="region" aria-label="测评数据，可横向滚动" tabindex="0"><table><thead><tr>'
        + "".join('<th scope="col">' + escape(col) + "</th>" for col in c["cols"])
        + "</tr></thead><tbody>"
        + "".join("<tr>" + "".join("<td>" + escape(v) + "</td>" for v in r) + "</tr>" for r in c["rows"])
        + "</tbody></table></div>"
    )
    src_links = (
        '<div class="cite-group">'
        + link("evidence#src-" + k, name + " · 在证据库查看引文与摘要 →", "cite")
        + f'<a class="cite-ext" href="{src}" target="_blank" rel="noopener noreferrer">原始链接 ↗</a>'
        + "</div>"
    )
    return f'<article class="benchmark" id="study-{k}"><div class="study-label">{c["task"]}　 /　 {note}</div>{heading}<p>{c["desc"]}</p>{table}<div class="note-box"><strong>口径与限制　</strong>{c["limit"]}</div>{src_links}{actions(k)}</article>'


def embedded(items):
    if not items:
        return ""
    keys = [b["ref"] for b in items]
    return '<h2 id="benchmarks">三、模型与工具差异</h2>' + link("benchmarks", "选择模型，跨研究对照 →", "compare-link") + "".join(render(cards[k]) for k in keys)


def build():
    for k, c in cards.items():
        more = (
            row("benchmarks", "打开模型与智能体对照", "选择版本与测量指标")
            if c["metrics"]
            else row("benchmarks", "浏览全部测评", "此项为汇总或人机协作对照研究，不拆分为单个模型打分。")
        )
        page(
            "bench-" + k,
            c["title"],
            head("测评资料　 /　 " + c["label"], c["title"])
            + render(c, True)
            + more
            + row(c["slug"] + "#study-" + k, "回到相关风险专题"),
            6,
            c["source"][0],
        )

    library_html = ""
    for grp in _store.benchmark_groups:
        gtitle = grp["title"]
        gkeys = grp["studies"]
        library_html += (
            f'<h3 class="group-title">{gtitle}</h3><div class="study-grid">'
            + "".join(
                row(
                    "bench-" + k,
                    cards[k]["label"],
                    cards[k]["task"] + " · " + cards[k]["source"][2] + ("" if cards[k]["metrics"] else " · 人机对照 / 仅汇总"),
                )
                for k in gkeys
            )
            + "</div>"
        )

    study_count = len(_store.benchmarks)
    page(
        "benchmarks",
        "模型与智能体对照",
        head(
            "BENCHMARKS　 /　 公开测评",
            "模型与智能体对照",
            "选一个版本查看已有结果，或并排比较最多四个。每行只比较同一研究、同一条件下的测量值；人机协作实验与汇总研究单独列在下方。",
        )
        + f'''
 <div class="bench-jumps"><a href="#matrix">查看结果 ↓</a><a href="#library">浏览 {study_count} 项研究 ↓</a><a href="evidence.html">证据库 →</a></div><div id="workbench">
 <div class="toolshelf"><div class="bench-top"><strong>选择模型或智能体</strong><button id="resetBench">恢复示例</button></div>
 <div id="picked"></div><div class="bench-pickers"><input type="search" id="filter-models" aria-label="按版本名称过滤两个选单" placeholder="搜索模型或智能体"><select id="oneModel" aria-label="单独查看一个版本"></select><select id="addModel" aria-label="添加模型或智能体"></select></div>
 <div class="presets"><span>试一试</span><button data-example="gpt">只看 GPT-5</button><button data-example="cn">中文事实问答</button><button data-example="agent">查看 Operator</button></div>
 <details id="measure"><summary>选择测量指标</summary><div id="measures"></div></details></div>
 <div class="bench-top"><h2>测评结果</h2>'''
        + actions("matrix")
        + '''</div>
 <div id="coverage"><div id="coverage-text"></div><button id="shared" aria-pressed="false">只看共同指标</button></div><div id="matrix" aria-live="polite"></div>
 <p class="bench-note">“—” 表示本指南未收录该项结果，不能当作零分。同名模型可能使用不同快照或工具环境。百分比、指数和召回率的含义不同，保留各项原值，不合计总分；人机协作实验（Nature Medicine / PNAS / Wharton）与产品现场审计方法不并入同一张模型得分表。</p>
 </div><h2 id="library">按主题浏览测评</h2><p>点击任意研究可查看完整任务设置、口径限制、证据库引文与原始出处链接。</p>'''
        + library_html
        + row("appendix#watch", "查看产品默认行为的测试方法", "尚未完成现场核查，查看测试方法"),
        6,
        "Benchmark 模型对比 智能体 人机协作 " + " ".join(sorted({m for c in cards.values() for r in c["metrics"].values() for m in r})),
    )
    (out / "bench-data.js").write_text("window.guideStudies=" + json.dumps(cards, ensure_ascii=False))
