# -*- coding: utf-8 -*-
"""Derive share cards and per-model measurements from guide/content/benchmarks/."""
import json
from pathlib import Path

from knowledge import refs
from layout import out, render_page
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


def build():
    for k, c in cards.items():
        more = (
            {"key": "benchmarks", "title": "打开模型与智能体对照", "sub": "选择版本与测量指标"}
            if c["metrics"]
            else {"key": "benchmarks", "title": "浏览全部测评", "sub": "此项为汇总或人机协作对照研究，不拆分为单个模型打分。"}
        )
        render_page(
            "benchmark_single.html",
            "bench-" + k,
            c["title"],
            6,
            c["source"][0],
            has_benchmarks=True,
            c=c,
            more=more,
        )

    groups = []
    for grp in _store.benchmark_groups:
        items = [
            {
                "key": "bench-" + k,
                "label": cards[k]["label"],
                "sub": cards[k]["task"] + " · " + cards[k]["source"][2] + ("" if cards[k]["metrics"] else " · 人机对照 / 仅汇总"),
            }
            for k in grp["studies"]
        ]
        groups.append({"title": grp["title"], "items": items})

    render_page(
        "benchmarks.html",
        "benchmarks",
        "模型与智能体对照",
        6,
        "Benchmark 模型对比 智能体 人机协作 " + " ".join(sorted({m for c in cards.values() for r in c["metrics"].values() for m in r})),
        has_benchmarks=True,
        study_count=len(_store.benchmarks),
        groups=groups,
    )
    (out / "bench-data.js").write_text("window.guideStudies=" + json.dumps(cards, ensure_ascii=False), encoding="utf-8")
