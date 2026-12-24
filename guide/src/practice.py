# -*- coding: utf-8 -*-
"""Chapter situational practice drills rendered via Jinja2 templates."""
from pathlib import Path
from content import unit_by_slug
from layout import render_page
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


def practice():
    total = len(_store.chapters)
    for f, (t, story, a, b, correct, why, how, u_slug) in enumerate(drills):
        key = f"practice-{f + 1}"
        ch_num = zh_num(f + 1)
        render_page(
            "practice.html",
            key,
            t,
            5,
            story + " " + a + " " + b,
            ch_num=ch_num,
            title=t,
            story=story,
            key=key,
            option_a=a,
            option_b=b,
        )
        next_key = f"chapter-{f + 2}" if f + 1 < total else "finish"
        next_label = "进入下一章" if f + 1 < total else f"读完{zh_num(total)}章，回顾要点"
        for j, answer in enumerate([a, b]):
            ok = j == correct
            letter = ("A", "B")[j]
            render_page(
                "practice_answer.html",
                key + "-" + "ab"[j],
                t + " · " + letter,
                5,
                title=t,
                choice_letter=letter,
                answer=answer,
                story=story,
                option_a=a,
                option_b=b,
                ok=ok,
                why=why,
                how=how,
                target_risk=u_slug,
                risk_title=unit_by_slug[u_slug][2],
                practice_key=key,
                next_key=next_key,
                next_label=next_label,
            )
