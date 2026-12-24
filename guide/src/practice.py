# -*- coding: utf-8 -*-
"""Chapter situational practice drills derived dynamically from guide/content/."""
from pathlib import Path
from layout import head, page, row, section, unit_by_slug
from loader import load_content, zh_num

_store = load_content(Path(__file__).resolve().parent.parent)

drills = [
    (
        ch["practice"]["title"],
        ch["practice"]["story"],
        ch["practice"]["options"][0],
        ch["practice"]["options"][1],
        ch["practice"]["correct"],
        ch["practice"]["why"],
        ch["practice"]["how"],
        ch["practice"]["target_risk"],
    )
    for ch in _store.chapters
]


def exercise(f):
    return row(
        f"practice-{f + 1}",
        "试着判断一下 · " + drills[f][0],
        "情境练习，约 30 秒",
    )


def practice():
    total = len(_store.chapters)
    for f, (t, story, a, b, correct, why, how, u_slug) in enumerate(drills):
        key = f"practice-{f + 1}"
        ch_num = zh_num(f + 1)
        page(
            key,
            t,
            head(f"情境练习　 /　 第{ch_num}章", t, story)
            + row(key + "-a", "A　" + a)
            + row(key + "-b", "B　" + b)
            + "<small>教学情境改编自指南旧版场景库，未使用真实用户记录。</small>",
            5,
            story + " " + a + " " + b,
        )
        next_key = f"chapter-{f + 2}" if f + 1 < total else "finish"
        next_label = "进入下一章" if f + 1 < total else f"读完{zh_num(total)}章，回顾要点"
        for j, answer in enumerate([a, b]):
            ok = j == correct
            page(
                key + "-" + "ab"[j],
                t + " · " + ("A", "B")[j],
                head("练习解析　 /　" + t, "你选了" + (" A", " B")[j], answer)
                + section("原题", story)
                + section("两种选择", "A　" + a + "<br>B　" + b)
                + section("这个选择更稳妥" if ok else "再留意这一步", why, "go" if ok else "check")
                + section("可以这样做", how)
                + row(u_slug, "回到风险说明 · " + unit_by_slug[u_slug][2])
                + row(key, "再选一次")
                + row(next_key, next_label),
                5,
            )
