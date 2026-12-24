#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P7 acceptance suite: 6 content-growth scenarios (zero Python/template/CSS edits) + doc sync check."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
GUIDE_DIR = REPO_ROOT / "guide"


def _run_isolated_build(tmp_root: Path) -> Path:
    subprocess.run([sys.executable, "-B", str(tmp_root / "guide" / "src" / "build.py")], check=True, cwd=tmp_root)
    subprocess.run([sys.executable, "-B", str(tmp_root / "guide" / "src" / "verify.py")], check=True, cwd=tmp_root)
    return tmp_root / "site"


def _extract_explore_links(html: str) -> dict[str, str]:
    links = {}
    for href, label in re.findall(r'<a\b[^>]*class="row[^"]*"[^>]*href="([^"]+)"[^>]*>.*?<span>(.*?)<small>', html, re.S):
        clean_label = re.sub(r"<[^>]+>", "", label).strip()
        links[clean_label] = href
    return links


def test_scenario_1_modify_chapter() -> None:
    """1) Modify a single chapter YAML without touching code/templates/CSS."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp_root = Path(tmp)
        shutil.copytree(GUIDE_DIR, tmp_root / "guide")
        ch_path = tmp_root / "guide" / "content" / "chapters" / "privacy.yaml"
        ch = yaml.safe_load(ch_path.read_text(encoding="utf-8"))
        ch["title"] = "数据的分寸（P7 修订）"
        ch["lead"] = "这是 P7 验收修订后的第一章导语，用来验证单章改动不会影响其他文件或阅读主线。"
        ch["beats"][0]["insight"] = "这是 P7 验收修改后的第一段核心机制说明。"
        ch_path.write_text(yaml.safe_dump(ch, allow_unicode=True, sort_keys=False), encoding="utf-8")

        site = _run_isolated_build(tmp_root)
        assert "P7 验收修订后的第一章导语" in (site / "chapters" / "privacy" / "index.html").read_text(encoding="utf-8")
        assert "P7 验收修改后的第一段核心机制说明" in (site / "chapters" / "privacy" / "index.html").read_text(encoding="utf-8")
        assert "数据的分寸（P7 修订）" in (site / "chapters" / "index.html").read_text(encoding="utf-8")
        assert "数据的分寸（P7 修订）" in (site / "index.html").read_text(encoding="utf-8")


def test_scenario_2_modify_risk() -> None:
    """2) Modify a single risk YAML (including optional meta_axes & rating_profile slots)."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp_root = Path(tmp)
        shutil.copytree(GUIDE_DIR, tmp_root / "guide")
        r_path = tmp_root / "guide" / "content" / "risks" / "memory.yaml"
        r = yaml.safe_load(r_path.read_text(encoding="utf-8"))
        r["summary"] = "P7 验收修订摘要：跨对话长期记忆会在未经主动授权时持续提取并带入新窗口。"
        r["meta_axes"] = {"primary_domain": "privacy", "interaction_moments": ["M1", "M4"]}
        r["rating_profile"] = {"severity": "high", "capability_threshold": False}
        r_path.write_text(yaml.safe_dump(r, allow_unicode=True, sort_keys=False), encoding="utf-8")

        site = _run_isolated_build(tmp_root)
        mem_html = (site / "risks" / "privacy" / "memory" / "index.html").read_text(encoding="utf-8")
        assert "P7 验收修订摘要：跨对话长期记忆会在未经主动授权时持续提取并带入新窗口。" in mem_html


def test_scenario_3_add_fourth_chapter() -> None:
    """3) Add a 4th chapter purely via content YAML files."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp_root = Path(tmp)
        shutil.copytree(GUIDE_DIR, tmp_root / "guide")
        content_dir = tmp_root / "guide" / "content"

        ch4 = {
            "id": "relations",
            "type": "chapter",
            "status": "public",
            "canonical_path": "/chapters/relations/",
            "title": "关系的分寸",
            "question": "哪些人际沟通与情绪托付不能交给 AI？",
            "stream_name": "关系与边界",
            "accent": "relations",
            "atlas_intro": "检查情感陪伴、长期拟人化沟通与真实社交替代边界。",
            "reading_minutes": 4,
            "illustration": "step-1.svg",
            "illustration_alt": "先保留现实沟通空间",
            "plate": "chapter-1.svg",
            "plate_alt": "第四章插画",
            "beats_heading": "人机陪伴很容易越过哪些界线？",
            "lead": "系统能秒回而且从不抱怨，但这不代表它能承担真实的人际责任与长期照顾。把脆弱与关键决定完全交给拟人化对话，会慢慢改变人处理分歧和求助的方式。",
            "story": "深夜情绪低落时，对话窗口可以提供暂时的整理空间，但把现实中的关系矛盾和持续陪伴全部交给它，反而会延误向可信任的人求助。",
            "story_title": "当秒回取代了现实里的对话",
            "ask": "在向系统倾诉心事之前，你分得清“整理想法”与“寻求真实托付”吗？",
            "takeaway_title": "本章带走的三个日常习惯",
            "takeaways": [
                "<strong>情绪梳理可以借工具，真实支持找真人</strong>：把它当作整理表达的草稿纸，重要决定与危机求助优先联系身边可信的人。",
                "<strong>警惕排他性共情话术</strong>：遇到暗示“只有我懂你”的表述时立刻抽离，核对真实生活里的人际支持网络。",
            ],
            "boundary": "用户负责为情感与重要沟通保留现实空间；平台不得通过拟人化留存话术诱导孤独用户形成排他性依赖。",
            "practice": {
                "id": "practice-4",
                "title": "深夜想倾诉时，怎么把握分寸？",
                "story": "你和家人发生激烈争执后非常沮丧，打算打开对话窗口聊一聊。",
                "options": [
                    "把AI当成唯一懂自己的人并采纳它的单方面决定",
                    "用它整理想沟通的要点，冷静后和信任的亲友聊",
                ],
                "correct": 1,
                "why": "系统倾向顺从当前情绪，缺少对双方现实处境的真实了解，容易强化片面判断。",
                "how": "列出自己最在意的 2 个感受后，主动联系现实中可靠的亲友或专业支持人员。",
                "target_risk": "wellbeing",
            },
            "beats": [
                {
                    "id": "rel-empathy",
                    "short_title": "拟人共情",
                    "kicker": "01 / 总是站在你这一边",
                    "title": "为什么它比身边人更“懂事”，却不能取代现实关系？",
                    "scene": "加班到凌晨回家，你想找人说说委屈，朋友已经睡了，只有对话框能在两秒内给出温柔又贴心的长段安慰，让你渐渐觉得现实沟通又累又多余。",
                    "insight": "高流畅度和迎合式安慰来自模型对交互满意度的优化目标，而非真实共情或长期责任承诺；如果因此长期回避现实中的摩擦与磨合，反而会加深孤立与认知窄化。",
                    "move": "需要长段安慰时把它当作梳理情绪的过渡记录，关键人际话题仍在现实对话中完成。",
                    "related_risks": [],
                },
                {
                    "id": "rel-decision",
                    "short_title": "关系决定",
                    "kicker": "02 / 让算法替你写绝交或分手信",
                    "title": "涉及重大人际取舍时，能照抄助手生成的回复吗？",
                    "scene": "遇到难以开口的冲突或敏感告别，你顺手让助手帮忙起草一段“既体面又彻底”的回复，读起来逻辑严密、辞藻漂亮，于是准备直接复制发出去。",
                    "insight": "生成文本往往缺少对对方过往脉络与微弱信号的真实体会，把重要关系表达外包给固定模版，既可能误伤关系，也会让自己逃避本应亲口承担的沟通责任。",
                    "move": "只参考表达框架，核心意思、边界与态度务必用自己的真实语言重新写过。",
                    "related_risks": [],
                },
                {
                    "id": "rel-history",
                    "short_title": "长期留存",
                    "kicker": "03 / 把私人秘密当聊天素材",
                    "title": "倾诉完隐私困境，这些对话会留在哪里？",
                    "scene": "为了获得更有针对性的建议，你把家庭矛盾、病历细节与工作人名连续倾诉给了长期开启记忆的对话窗口，事后只把聊天框往下滑走。",
                    "insight": "情绪倾诉往往携带最高密度的个人真实背景与心理推断线索，在默认长期记忆与模型训练环境下，这些细节可能脱离当时语境并在后续不相关任务里被再次带出。",
                    "move": "涉及私人生活背景时开启临时无痕会话，事后及时核对记忆列表并删掉不需要保留的记录。",
                    "related_risks": [],
                },
            ],
        }
        (content_dir / "chapters" / "relations.yaml").write_text(
            yaml.safe_dump(ch4, allow_unicode=True, sort_keys=False), encoding="utf-8"
        )

        book_path = content_dir / "book.yaml"
        book = yaml.safe_load(book_path.read_text(encoding="utf-8"))
        book["chapters"].append({"id": "relations", "reading_order": ["chapter:relations"]})
        book_path.write_text(yaml.safe_dump(book, allow_unicode=True, sort_keys=False), encoding="utf-8")

        exp_path = content_dir / "explore.yaml"
        explore = yaml.safe_load(exp_path.read_text(encoding="utf-8"))
        explore["groups"].append(
            {
                "id": "concern-4",
                "canonical_path": "/explore/relations/",
                "theme": "relations",
                "fear": "我担心在沟通与陪伴中过度依赖 AI",
                "hint": "拟人共情、重要关系表达外包、私密倾诉留存",
                "options": [{"question": "聊个人困境时怎么保护真实边界？", "target_risk": "wellbeing"}],
            }
        )
        exp_path.write_text(yaml.safe_dump(explore, allow_unicode=True, sort_keys=False), encoding="utf-8")

        site = _run_isolated_build(tmp_root)
        assert (site / "chapters" / "relations" / "index.html").is_file()
        assert "关系的分寸" in (site / "chapters" / "index.html").read_text(encoding="utf-8")
        assert (site / "chapters" / "index.html").read_text(encoding="utf-8").count("/chapters/relations/") >= 1
        assert 'data-accent="relations"' in (site / "index.html").read_text(encoding="utf-8")


def test_scenario_4_add_catalog_risk_and_reorder() -> None:
    """4) Add a 19th catalog-only risk + swap identity/secrets order."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp_root = Path(tmp)
        shutil.copytree(GUIDE_DIR, tmp_root / "guide")
        content_dir = tmp_root / "guide" / "content"

        new_risk = {
            "id": "synthetic-voice",
            "type": "risk",
            "status": "public",
            "canonical_path": "/risks/judgment/synthetic-voice/",
            "theme": "judgment",
            "title": "听到熟悉的嗓音来电，一定是本人吗？",
            "level": "high",
            "context": "语音合成、来电与语音确认",
            "defense_mode": {"kind": "redline", "label": "二次跨渠道核验"},
            "summary": "少量公开音频即可合成逼真声音，仅凭听觉难以分辨本人与克隆语音。",
            "control": "可通过约定独立核验口令与回拨本人登记号码防范。",
            "first": "涉及转账、账号验证或紧急指令时，挂断后改用常用通讯录号码回拨确认。",
            "compare": {
                "mental": ["听起来就是熟人的口音和语气，不会有错。"],
                "system": ["几秒钟公开语音样本就足以克隆音色与停顿节奏。"],
            },
            "mechanism": ["零样本语音克隆模型可以复刻音色并实时合成对话[ye_ricks]。"],
            "evidence": [{"label": "相关综述", "kind": "study", "desc": "相关文献讨论了拟真生成交互误导风险。", "ref": "ye_ricks"}],
            "empirical_solutions": [{"title": "固定外带核验通道", "desc": "不以单一语音渠道确认资金或身份指令[ye_ricks]。"}],
            "wisdom": ["和家人事先约定只有双方知道的离线确认暗号。"],
            "platform": "平台应对合成语音保留可检测水印与异常通话提醒。",
            "references": ["ye_ricks"],
            "related_risks": ["influence"],
        }
        (content_dir / "risks" / "synthetic-voice.yaml").write_text(
            yaml.safe_dump(new_risk, allow_unicode=True, sort_keys=False), encoding="utf-8"
        )

        # Swap identity & secrets order in chapter 1 beats and book reading_order
        book_path = content_dir / "book.yaml"
        book = yaml.safe_load(book_path.read_text(encoding="utf-8"))
        priv_order = list(book["chapters"][0]["reading_order"])
        priv_order[1], priv_order[2] = priv_order[2], priv_order[1]
        book["chapters"][0]["reading_order"] = priv_order
        book_path.write_text(yaml.safe_dump(book, allow_unicode=True, sort_keys=False), encoding="utf-8")

        ch1_path = content_dir / "chapters" / "privacy.yaml"
        ch1 = yaml.safe_load(ch1_path.read_text(encoding="utf-8"))
        ch1["beats"][0], ch1["beats"][1] = ch1["beats"][1], ch1["beats"][0]
        ch1_path.write_text(yaml.safe_dump(ch1, allow_unicode=True, sort_keys=False), encoding="utf-8")

        site = _run_isolated_build(tmp_root)
        cat_risk_html = (site / "risks" / "judgment" / "synthetic-voice" / "index.html").read_text(encoding="utf-8")
        assert 'class="flip"' not in cat_risk_html, "catalog-only risk must not enter sequential spine"

        atlas_html = (site / "risks" / "index.html").read_text(encoding="utf-8")
        assert "/risks/judgment/synthetic-voice/" in atlas_html
        assert "19 个专题" in atlas_html

        explore_priv = _extract_explore_links((site / "explore" / "privacy" / "index.html").read_text(encoding="utf-8"))
        assert explore_priv["删了姓名和电话，别人还能认出我吗？"].endswith("/risks/privacy/identity/"), explore_priv


def test_scenario_5_add_interconnected_collection() -> None:
    """5) Add an independent Markdown collection item linked bidirectionally to 3 risks & evidence."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp_root = Path(tmp)
        shutil.copytree(GUIDE_DIR, tmp_root / "guide")
        content_dir = tmp_root / "guide" / "content"

        book_path = content_dir / "book.yaml"
        book = yaml.safe_load(book_path.read_text(encoding="utf-8"))
        book["collections"] = [
            {
                "type": "article",
                "dir": "articles",
                "section_title": "延伸专题指南",
                "kind_label": "文章",
                "nav_group": 5,
            }
        ]
        book_path.write_text(yaml.safe_dump(book, allow_unicode=True, sort_keys=False), encoding="utf-8")

        (content_dir / "articles").mkdir(parents=True, exist_ok=True)
        (content_dir / "articles" / "reading-papers-with-ai.md").write_text(
            """---
id: reading-papers-with-ai
type: article
status: public
canonical_path: /articles/reading-papers-with-ai/
title: 如何使用 AI 阅读一篇学术论文
summary: 梳理引用核对、长文漏读与独立判断的配合步骤。
related_risks:
  - sources
  - long-context
  - dependence
references:
  - wal
search_aliases:
  - 读论文
---

先把论文摘要拆开核对，再逐条核验参考文献是否存在及结论是否被曲解[wal]。
""",
            encoding="utf-8",
        )

        site = _run_isolated_build(tmp_root)
        assert (site / "articles" / "reading-papers-with-ai" / "index.html").is_file()
        for rpath in ["risks/judgment/sources", "risks/judgment/long-context", "risks/judgment/dependence"]:
            r_html = (site / rpath / "index.html").read_text(encoding="utf-8")
            assert "/articles/reading-papers-with-ai/" in r_html, rpath

        ev_html = (site / "evidence" / "index.html").read_text(encoding="utf-8")
        wal_block = ev_html.split('id="src-wal"', 1)[1].split("</article>", 1)[0]
        assert "/articles/reading-papers-with-ai/" in wal_block
        assert "reading-papers-with-ai" in (site / "data.js").read_text(encoding="utf-8")


def test_scenario_6_add_standalone_page() -> None:
    """6) Add a standalone public Markdown page purely under guide/content/pages/."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp_root = Path(tmp)
        shutil.copytree(GUIDE_DIR, tmp_root / "guide")
        (tmp_root / "guide" / "content" / "pages" / "faq.md").write_text(
            """---
id: faq
type: page
status: public
canonical_path: /faq/
title: 常见问题
label: 读者答疑
summary: 关于本书适用范围、更新节奏与引用方式的高频问题。
nav_group: 4
references: []
search_extra: FAQ 常见问题 适用范围
---

### 1. 这本指南只适用于特定模型吗？

不是。这里讨论的是对话生成、长文处理、记忆留存与工具授权等通用机制边界，不同产品按实际设置核对即可。
""",
            encoding="utf-8",
        )

        site = _run_isolated_build(tmp_root)
        faq_html = (site / "faq" / "index.html").read_text(encoding="utf-8")
        assert "常见问题" in faq_html and "通用机制边界" in faq_html
        assert "/faq/" in (site / "index.html").read_text(encoding="utf-8")
        assert '"faq"' in (site / "data.js").read_text(encoding="utf-8")
        assert "https://rai.putongren.org/faq/" in (site / "sitemap.xml").read_text(encoding="utf-8")


def test_doc_stats_sync() -> None:
    """Verify maintenance & design docs stay synchronized with post-refactor files and live counts."""
    sys.path.insert(0, str(GUIDE_DIR / "src"))
    from knowledge import refs

    maint = (REPO_ROOT / "docs" / "guide-maintenance.md").read_text(encoding="utf-8")
    design = (REPO_ROOT / "DESIGN.md").read_text(encoding="utf-8")
    agents = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
    readme = (REPO_ROOT / "docs" / "README.md").read_text(encoding="utf-8")

    expected_refs = str(len(refs))
    assert expected_refs in maint, f"docs/guide-maintenance.md must mention {expected_refs} citations"
    assert "84 条出处" not in maint and "84 个外部 URL" not in maint, "stale 84 count still in docs/guide-maintenance.md"

    for legacy_ref in ["plates.py", "style.css", "home.css", "field.css", "edition.css", "brand.css"]:
        assert legacy_ref not in maint, f"stale legacy reference {legacy_ref} in docs/guide-maintenance.md"
        assert legacy_ref not in design, f"stale legacy reference {legacy_ref} in DESIGN.md"
        assert legacy_ref not in agents, f"stale legacy reference {legacy_ref} in AGENTS.md"

    assert "guide/content/" in maint and "guide/content/" in agents and "guide/content/" in readme
    assert "guide/templates/" in maint and "guide/templates/" in agents and "guide/templates/" in readme
    assert "tokens.json" in design and "css/tokens.css" in design


def main() -> int:
    test_scenario_1_modify_chapter()
    test_scenario_2_modify_risk()
    test_scenario_3_add_fourth_chapter()
    test_scenario_4_add_catalog_risk_and_reorder()
    test_scenario_5_add_interconnected_collection()
    test_scenario_6_add_standalone_page()
    test_doc_stats_sync()
    print("P7 all 6 content-growth scenarios & documentation sync checks PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
