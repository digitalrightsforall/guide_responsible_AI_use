#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P6 regression test: 5-layer CSS decoupling, single-source tokens, and visual flexibility."""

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
CSS_DIR = GUIDE_DIR / "assets" / "css"
SITE_DIR = REPO_ROOT / "site"

LEGACY_REMOVED = [
    "style.css",
    "home.css",
    "field.css",
    "guide.css",
    "edition.css",
    "brand.css",
    "vista.webp",
    "scene-0.webp",
    "scene-1.webp",
    "scene-2.webp",
    "land.svg",
]


def test_css_layers_and_removed_assets() -> None:
    css_files = sorted(CSS_DIR.glob("*.css"))
    assert [p.name for p in css_files] == ["base.css", "components.css", "layout.css", "pages.css"]
    for p in css_files:
        text = p.read_text(encoding="utf-8")
        assert ".type-" not in text, f"Chinese/content .type- selector left in {p.name}"
        assert "[data-level=" not in text, f"Chinese [data-level=...] left in {p.name}"
        assert not re.search(r"\.sev(?:极高|高|中)", text), f"Chinese .sev* selector left in {p.name}"
        assert "[data-page=" not in text, f"page-ID CSS coupling [data-page=] left in {p.name}"
        assert ":root" not in text, f"hand-authored :root tokens left in {p.name}; use tokens.json"

    for name in LEGACY_REMOVED:
        assert not (GUIDE_DIR / "assets" / name).exists(), f"stale asset still in guide/assets/: {name}"
        assert not (SITE_DIR / name).exists(), f"stale asset still emitted in site/: {name}"


def test_single_source_tokens_and_bench_config() -> None:
    bench_js = (GUIDE_DIR / "assets" / "bench.js").read_text(encoding="utf-8")
    assert "window.guideBenchConfig" in bench_js
    assert not re.search(r"#[0-9a-fA-F]{3,8}", bench_js), "hardcoded hex color in bench.js"
    assert "PingFang SC" not in bench_js, "hardcoded font stack in bench.js"
    assert "c.key==='liu'" not in bench_js and "c.key === 'liu'" not in bench_js, "study key special-case in bench.js"

    app_js = (GUIDE_DIR / "assets" / "app.js").read_text(encoding="utf-8")
    assert "type-'" not in app_js and "dataset.kind" in app_js, "app.js must set dataset.kind"

    tokens = json.loads((GUIDE_DIR / "content" / "tokens.json").read_text(encoding="utf-8"))
    tokens_css = (SITE_DIR / "css" / "tokens.css").read_text(encoding="utf-8")
    for k, v in tokens["colors"].items():
        assert f"--{k}: {v};" in tokens_css, f"missing color token --{k}"
    for k, v in tokens["fonts"].items():
        assert f"--font-{k}: {v};" in tokens_css, f"missing font token --font-{k}"
    for k, v in tokens["radii"].items():
        assert f"--radius-{k}: {v};" in tokens_css, f"missing radius token --radius-{k}"
    for k, v in tokens["containers"].items():
        assert f"--container-{k}: {v};" in tokens_css, f"missing container token --container-{k}"

    cfg_raw = (SITE_DIR / "bench-config.js").read_text(encoding="utf-8").split("=", 1)[1].rstrip(";\n ")
    cfg = json.loads(cfg_raw)
    book = yaml.safe_load((GUIDE_DIR / "content" / "book.yaml").read_text(encoding="utf-8"))
    assert cfg["brandName"] == book["brand"]["name"]
    assert cfg["subtitle"] == book["brand"]["subtitle"]
    assert cfg["presets"] == tokens["bench"]["presets"]
    assert cfg["colWidths"] == tokens["bench"]["colWidths"]
    for k, v in tokens["bench"]["canvas"].items():
        assert cfg["theme"][k] == v, (k, cfg["theme"].get(k), v)

    frozen_metrics = json.loads((GUIDE_DIR / "migrations" / "benchmark-metric-ids.json").read_text(encoding="utf-8"))
    assert len(cfg["metricAliases"]) == frozen_metrics["metrics_count"] == 30
    for item in frozen_metrics["metrics"]:
        assert cfg["metricAliases"][item["legacy_id"]] == item["stable_id"]
        assert cfg["stableMetricIds"][item["study_key"]][item["label"]] == item["stable_id"]


def test_multichapter_layout_stress() -> None:
    """Verify home cards & layout scale cleanly from 3 to 4 and 6 chapters without Python/CSS changes."""
    for target_count in (4, 6):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            shutil.copytree(GUIDE_DIR, tmp_root / "guide")
            content_dir = tmp_root / "guide" / "content"
            book = yaml.safe_load((content_dir / "book.yaml").read_text(encoding="utf-8"))
            explore = yaml.safe_load((content_dir / "explore.yaml").read_text(encoding="utf-8"))

            for idx in range(4, target_count + 1):
                cid = f"extra-ch-{idx}"
                extra_ch = {
                    "id": cid,
                    "type": "chapter",
                    "status": "public",
                    "canonical_path": f"/chapters/{cid}/",
                    "title": f"扩展章 {idx}",
                    "question": f"这是第 {idx} 个扩展问题吗？",
                    "stream_name": f"扩展主题 {idx}",
                    "accent": ["privacy", "judgment", "control"][(idx - 1) % 3],
                    "atlas_intro": f"第 {idx} 章的风险图谱说明。",
                    "reading_minutes": 3,
                    "illustration": "step-1.svg",
                    "illustration_alt": "章节插图",
                    "plate": "chapter-1.svg",
                    "plate_alt": "全章插图",
                    "beats_heading": "需要关注的分寸",
                    "lead": "本扩展章用于验证多章网格扩展时的构建、排版与语义属性。读者在把日常任务交给新功能之前，需要先分清哪些输入会留下长期记录，哪些输出需要复核原始出处，哪些授权边界不能只靠默认开关保护。",
                    "story": "用户在使用扩展能力时，先核对边界与默认设置，再决定是否授权执行或引用结果。",
                    "story_title": f"第 {idx} 章示例情境",
                    "ask": "在进入正式操作前，你知道这一步默认保留了哪些权限或历史记录吗？",
                    "takeaway_title": "本章核心提示",
                    "takeaways": [
                        "先检查默认开关与权限范围，避免在未确认前将全量历史或工作文件接入外部处理流程。",
                        "任何涉及金额、公开署名、他人隐私或不可逆修改的操作，都必须保留人工最后核验环节。",
                    ],
                    "boundary": "用户负责核验目标范围、缩窄权限并复核外部事实；平台负责以清晰可见的方式提示默认记忆、自动执行与授权边界，不以默认开启或诱导话术替代清晰授权。",
                    "practice": {
                        "id": f"practice-{idx}",
                        "title": f"权限判断 {idx}",
                        "story": f"第 {idx} 章情境练习：遇到不明确权限或默认设置时，该如何控制范围？",
                        "options": [
                            "直接全量授权并跳过确认",
                            "先用最小测试样例并核对权限",
                        ],
                        "correct": 1,
                        "why": "直接全量授权会把无关资料和系统操作暴露在未核验的默认行为之下。",
                        "how": "先用不含敏感信息的单条样例测试，确认无误再扩大范围。",
                        "target_risk": "memory",
                    },
                    "beats": [
                        {
                            "id": f"beat-{cid}-1",
                            "short_title": "最小范围",
                            "kicker": "01 · 边界核对",
                            "title": "先用最小示例测试",
                            "scene": "正式批量操作前，先用不含敏感信息的单条样例跑通流程，观察系统会改动或记住什么，不要一上来就全量接入。",
                            "insight": "只暴露必要的最小样例，可以在不承担正式后果的前提下发现默认行为偏差，同时更容易观察工具在隐式上下文与跨步传递中的真实表现，避免一次性放大误差。",
                            "move": "先跑单条测试样例，确认无误再扩大范围。",
                            "related_risks": [],
                        },
                        {
                            "id": f"beat-{cid}-2",
                            "short_title": "人工复核",
                            "kicker": "02 · 结果校验",
                            "title": "关键步骤保留人工复核",
                            "scene": "当助手连续完成多步整理与起草时，看似流畅的结果很容易掩盖前置假设漂移或局部遗漏。",
                            "insight": "越是看似省力的长链路自动化流程，越需要在对外发送、正式决策或资金执行前切出清晰的人工确认检查点，确保出错影响可控。",
                            "move": "在关键外发或执行节点前设置手动暂停与逐项核对清单。",
                            "related_risks": [],
                        },
                        {
                            "id": f"beat-{cid}-3",
                            "short_title": "历史留存",
                            "kicker": "03 · 记录管理",
                            "title": "定期清理不必要的上下文历史",
                            "scene": "临时试验过多次的草稿或调试对话如果没有及时清理，往往会持续残留在侧边栏历史与长期检索池里，成为后续问答的隐式背景。",
                            "insight": "临时上下文积累得越多，后续对话就越容易受到过期前提和混杂资料的干扰，定期整理会话与上传库能同时降低误用与信息泄露风险。",
                            "move": "完成阶段性任务后清理无关测试会话，并核对账户设置中的长期记忆开关。",
                            "related_risks": [],
                        },
                        {
                            "id": f"beat-{cid}-4",
                            "short_title": "责任边界",
                            "kicker": "04 · 对外发布",
                            "title": "明确最终署名人与责任归属",
                            "scene": "多人协作或对外发布由辅助工具整理的材料时，如果没有指定明确核对人，往往会出现每个人都以为别人已经核验过的责任盲区。",
                            "insight": "工具可以分担初稿检索与格式排版，但不能替代人类承担真实性核查与合规审核义务，任何公开发布都需要清晰的第一核对人。",
                            "move": "在对外发布前指定负责核对原始出处与合规边界的具体人员。",
                            "related_risks": [],
                        },
                    ],
                }
                (content_dir / "chapters" / f"{cid}.yaml").write_text(
                    yaml.safe_dump(extra_ch, allow_unicode=True, sort_keys=False), encoding="utf-8"
                )
                book["chapters"].append({"id": cid, "reading_order": [f"chapter:{cid}"]})
                explore["groups"].append(
                    {
                        "id": f"concern-{idx}",
                        "canonical_path": f"/explore/{cid}/",
                        "theme": cid,
                        "fear": f"担心第 {idx} 类扩展问题",
                        "hint": "从具体情况开始排查。",
                        "options": [{"question": "需要先做最小测试吗？", "target_risk": "memory"}],
                    }
                )

            (content_dir / "book.yaml").write_text(
                yaml.safe_dump(book, allow_unicode=True, sort_keys=False), encoding="utf-8"
            )
            (content_dir / "explore.yaml").write_text(
                yaml.safe_dump(explore, allow_unicode=True, sort_keys=False), encoding="utf-8"
            )

            subprocess.run([sys.executable, "-B", str(tmp_root / "guide" / "src" / "build.py")], check=True, cwd=tmp_root)
            subprocess.run([sys.executable, "-B", str(tmp_root / "guide" / "src" / "verify.py")], check=True, cwd=tmp_root)

            home_html = (tmp_root / "site" / "index.html").read_text(encoding="utf-8")
            assert home_html.count('data-accent="') == target_count, (target_count, home_html.count('data-accent="'))
            assert 'data-layout="home"' in home_html


def main() -> int:
    test_css_layers_and_removed_assets()
    test_single_source_tokens_and_bench_config()
    test_multichapter_layout_stress()
    print("P6 visual decoupling & single-source token checks PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
