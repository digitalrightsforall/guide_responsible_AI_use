#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P2 extensibility & strict loader verification (zero Python code changes required)."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
GUIDE_SRC = REPO_ROOT / "guide" / "src"

if str(GUIDE_SRC) not in sys.path:
    sys.path.insert(0, str(GUIDE_SRC))

from loader import load_content


def test_strict_loader_rejections() -> None:
    # 1. Duplicate YAML keys must fail
    with tempfile.TemporaryDirectory() as tmp:
        tmp_guide = Path(tmp) / "guide"
        shutil.copytree(REPO_ROOT / "guide" / "content", tmp_guide / "content")
        risk_file = tmp_guide / "content" / "risks" / "memory.yaml"
        risk_file.write_text(risk_file.read_text(encoding="utf-8") + "\ntitle: duplicate\n", encoding="utf-8")
        try:
            load_content(tmp_guide, use_cache=False)
            raise AssertionError("Expected duplicate YAML key to raise ValueError")
        except ValueError as exc:
            assert "Duplicate YAML key" in str(exc), exc

    # 2. Unknown schema field must fail
    with tempfile.TemporaryDirectory() as tmp:
        tmp_guide = Path(tmp) / "guide"
        shutil.copytree(REPO_ROOT / "guide" / "content", tmp_guide / "content")
        risk_file = tmp_guide / "content" / "risks" / "memory.yaml"
        risk_file.write_text(risk_file.read_text(encoding="utf-8") + "\nunknown_typo_field: 123\n", encoding="utf-8")
        try:
            load_content(tmp_guide, use_cache=False)
            raise AssertionError("Expected unknown YAML field to raise ValueError")
        except ValueError as exc:
            assert "unknown key" in str(exc), exc

    # 3. Single-spine duplicate reading_order entry must fail
    with tempfile.TemporaryDirectory() as tmp:
        tmp_guide = Path(tmp) / "guide"
        shutil.copytree(REPO_ROOT / "guide" / "content", tmp_guide / "content")
        book_file = tmp_guide / "content" / "book.yaml"
        book_data = yaml.safe_load(book_file.read_text(encoding="utf-8"))
        book_data["chapters"][1]["reading_order"].append("risk:memory")
        book_file.write_text(yaml.safe_dump(book_data, allow_unicode=True, sort_keys=False), encoding="utf-8")
        try:
            load_content(tmp_guide, use_cache=False)
            raise AssertionError("Expected duplicate reading_order to raise ValueError")
        except ValueError as exc:
            assert "Single-spine".lower() in str(exc).lower(), exc


def test_fourth_chapter_and_catalog_only_risk() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_root = Path(tmp)
        shutil.copytree(REPO_ROOT / "guide", tmp_root / "guide")
        content_dir = tmp_root / "guide" / "content"

        # Add a risk inside the new 4th chapter AND a catalog-only risk in privacy (NOT in reading_order)
        companionship_risk = {
            "id": "companionship-bond",
            "type": "risk",
            "status": "public",
            "canonical_path": "/risks/relationships/companionship-bond/",
            "theme": "relationships",
            "title": "把陪伴型 AI 当成唯一倾诉对象，会改变人际边界吗？",
            "level": "high",
            "context": "情感陪伴、长期闲聊",
            "defense_mode": {"kind": "limit", "label": "保持现实社交边界"},
            "summary": "长期依赖拟人化回应可能让人减少现实沟通意愿。",
            "control": "可自行设定使用时长与关系定位。",
            "first": "把重要人际问题留给现实中的朋友或家人讨论。",
            "compare": {
                "mental": ["觉得它比身边人更有耐心，所以更值得倾诉。"],
                "system": ["对话系统经过留存与共情优化，但并不承担现实关系责任。"],
            },
            "mechanism": ["拟人化回应会放大安全感错觉[ye_ricks]。"],
            "evidence": [{"label": "实证综述", "kind": "study", "desc": "相关研究综述了聊天机器人对人际行为的影响。", "ref": "ye_ricks"}],
            "empirical_solutions": [{"title": "明确工具定位", "desc": "不把对话机器人的共情视作真实承诺[ye_ricks]。"}],
            "wisdom": ["感到孤立时优先联系现实中可信任的人。"],
            "platform": "平台应避免诱导排他依赖。",
            "references": ["ye_ricks"],
            "related_risks": ["wellbeing"],
            "meta_axes": {"primary_domain": "agency", "interaction_moments": ["M2"]},
            "rating_profile": {"severity": "high", "capability_threshold": False},
        }
        (content_dir / "risks" / "companionship-bond.yaml").write_text(
            yaml.safe_dump(companionship_risk, allow_unicode=True, sort_keys=False),
            encoding="utf-8",
        )

        shadow_risk = {
            "id": "shadow-ai",
            "type": "risk",
            "status": "public",
            "canonical_path": "/risks/privacy/shadow-ai/",
            "theme": "privacy",
            "title": "未经登记使用个人账号处理工作文档，会有哪些风险？",
            "level": "medium",
            "context": "自带工具办公（Shadow AI）",
            "defense_mode": {"kind": "speedbump", "label": "核对机构工具清单"},
            "summary": "绕开机构授权使用个人 AI 账号，会失去留存协议与审计边界。",
            "control": "可改用机构批准的账号与环境。",
            "first": "先确认单位是否允许将此类工作文稿输入个人订阅工具。",
            "compare": {
                "mental": ["自己花钱买的账号更干净安全。"],
                "system": ["个人版条款往往缺少企业零留存与统一审计保障。"],
            },
            "mechanism": ["个人免费或标准订阅版与企业零留存条款不同[openai_dc]。"],
            "evidence": [{"label": "产品文档", "kind": "policy", "desc": "不同账号类型的默认数据控制策略不同。", "ref": "openai_dc"}],
            "empirical_solutions": [{"title": "走机构授权通道", "desc": "工作资料仅在获批环境处理[openai_dc]。"}],
            "wisdom": ["不要用个人账号代跑机构附件。"],
            "platform": "机构应提供易用合规入口。",
            "references": ["openai_dc"],
            "related_risks": ["secrets"],
        }
        (content_dir / "risks" / "shadow-ai.yaml").write_text(
            yaml.safe_dump(shadow_risk, allow_unicode=True, sort_keys=False),
            encoding="utf-8",
        )

        # Add 4th chapter YAML (reusing existing art asset step-1.svg / chapter-1.svg for the fixture)
        ch4 = {
            "id": "relationships",
            "type": "chapter",
            "status": "public",
            "canonical_path": "/chapters/relationships/",
            "title": "关系的分寸",
            "question": "哪些人际沟通与判断不能外包？",
            "stream_name": "关系与共情",
            "accent": "relationships",
            "atlas_intro": "检查拟人化陪伴、关系替代与共情外包的边界。",
            "reading_minutes": 3,
            "illustration": "step-1.svg",
            "illustration_alt": "先留出思考空间",
            "plate": "chapter-1.svg",
            "plate_alt": "第四章插画",
            "beats_heading": "什么时候不该让 AI 替你开口？",
            "lead": "第四章导读：关系与边界需要亲自经营，下面是核心观察与行动提示，供读者在进入日常对话前停下来核对一次彼此的真实期望与责任归属。",
            "story": "第四章故事",
            "story_title": "把关切留给真人",
            "ask": "这句话如果是你对亲友说的，你愿意由机器替你起草和回应吗？",
            "takeaway_title": "本章带走的提醒",
            "takeaways": ["<strong>重要关系自己表达</strong>：不把陪伴框当成真实人际替代。"],
            "boundary": "平台不应通过拟人化话术诱导用户孤立。",
            "beats": [
                {
                    "id": "companionship-bond",
                    "short_title": "陪伴边界",
                    "kicker": "01 / 当对话比人更有耐心",
                    "title": "把陪伴型 AI 当成唯一倾诉对象，会改变人际边界吗？",
                    "scene": "深夜情绪低落时，你更愿意跟随时秒回的聊天窗口说话，而不愿打扰身边的朋友，甚至开始觉得只有 AI 才真正理解自己的感受和处境。",
                    "insight": "聊天系统的顺从与即时反馈很容易营造出无条件的接纳感，久而久之会削弱现实中磨合分歧的意愿，并让人忽略它其实无法承担任何现实托付。",
                    "move": "把AI当作整理思路的草稿纸，需要真实支持时优先联系身边可信的人。",
                    "related_risks": ["companionship-bond"],
                }
            ],
            "practice": {
                "id": "practice-4",
                "title": "该发给朋友还是发给 AI？",
                "story": "你和好友产生了误会，需要沟通。",
                "options": ["让 AI 写一段极有说服力的模板直接复制发送", "自己写下真实感受后再决定如何开口"],
                "correct": 1,
                "why": "真实沟通依靠诚意而非标准话术。",
                "how": "用自己的语言说明关切与困惑。",
                "target_risk": "companionship-bond",
            },
        }
        # Pad beats text length slightly so > 1200 chars threshold in verify.py is satisfied naturally
        ch4["lead"] += " " + ("保持对现实关系与自我边界的清醒判断，是长期安全使用对话工具的重要前提。" * 12)
        (content_dir / "chapters" / "relationships.yaml").write_text(
            yaml.safe_dump(ch4, allow_unicode=True, sort_keys=False),
            encoding="utf-8",
        )

        # Register chapter 4 in book.yaml (note: shadow-ai is intentionally NOT in reading_order!)
        book_file = content_dir / "book.yaml"
        book_data = yaml.safe_load(book_file.read_text(encoding="utf-8"))
        book_data["chapters"].append(
            {
                "id": "relationships",
                "reading_order": ["chapter:relationships", "risk:companionship-bond"],
            }
        )
        book_file.write_text(yaml.safe_dump(book_data, allow_unicode=True, sort_keys=False), encoding="utf-8")

        # Add explore group 4
        explore_file = content_dir / "explore.yaml"
        explore_data = yaml.safe_load(explore_file.read_text(encoding="utf-8"))
        explore_data["groups"].append(
            {
                "id": "concern-4",
                "canonical_path": "/explore/relationships/",
                "theme": "relationships",
                "fear": "我担心在关系里过度依赖 AI",
                "hint": "陪伴依赖、关系边界",
                "options": [{"question": "把陪伴型 AI 当成唯一倾诉对象，会改变人际边界吗？", "target_risk": "companionship-bond"}],
            }
        )
        explore_file.write_text(yaml.safe_dump(explore_data, allow_unicode=True, sort_keys=False), encoding="utf-8")

        subprocess.run([sys.executable, "-B", str(tmp_root / "guide" / "src" / "build.py")], check=True, cwd=tmp_root)
        subprocess.run([sys.executable, "-B", str(tmp_root / "guide" / "src" / "verify.py")], check=True, cwd=tmp_root)

        tmp_site = tmp_root / "site"
        ch4_html = (tmp_site / "chapters" / "relationships" / "index.html").read_text(encoding="utf-8")
        assert "第四章 · 关系的分寸" in ch4_html
        assert "/risks/relationships/companionship-bond/" in ch4_html

        shadow_html = (tmp_site / "risks" / "privacy" / "shadow-ai" / "index.html").read_text(encoding="utf-8")
        assert 'class="flip"' not in shadow_html, "catalog-only risk must not render sequential pager"
        assert (tmp_site / "risks" / "privacy" / "shadow-ai" / "evidence" / "index.html").is_file()
        assert "/risks/privacy/shadow-ai/" in (tmp_site / "risks" / "index.html").read_text(encoding="utf-8")


def main() -> int:
    test_strict_loader_rejections()
    test_fourth_chapter_and_catalog_only_risk()
    print("P2 extensibility checks PASSED (strict loader + 4th chapter + catalog-only risk).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
