#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P3 extensibility fixture: add an interconnected Markdown collection type with zero Python edits."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_custom_interconnected_collection() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_root = Path(tmp)
        shutil.copytree(REPO_ROOT / "guide", tmp_root / "guide")
        content_dir = tmp_root / "guide" / "content"

        # Register a brand-new 'article' collection in book.yaml without creating empty dirs in main repo
        book_path = content_dir / "book.yaml"
        book_data = yaml.safe_load(book_path.read_text(encoding="utf-8"))
        book_data["collections"] = [
            {
                "type": "article",
                "dir": "articles",
                "section_title": "延伸专题指南",
                "kind_label": "文章",
                "nav_group": 5,
            }
        ]
        book_path.write_text(yaml.safe_dump(book_data, allow_unicode=True, sort_keys=False), encoding="utf-8")

        articles_dir = content_dir / "articles"
        articles_dir.mkdir(parents=True, exist_ok=True)
        article_md = """---
id: reading-papers-with-ai
type: article
status: public
canonical_path: /articles/reading-papers-with-ai/
title: 如何使用 AI 阅读一篇学术论文
summary: 拆解综述检索、引文核对与长文漏读边界。
related_risks:
  - sources
  - long-context
references:
  - wal
  - lost_middle
search_aliases:
  - 读论文
  - 学术阅读
---

使用助手总结英文论文时，先核对引文真实性[wal]，再回原文对照限制条件[lost_middle]。

```text
# 代码块里的 [wal] 不得被展开为引文链接
```
"""
        (articles_dir / "reading-papers-with-ai.md").write_text(article_md, encoding="utf-8")

        subprocess.run([sys.executable, "-B", str(tmp_root / "guide" / "src" / "build.py")], check=True, cwd=tmp_root)
        subprocess.run([sys.executable, "-B", str(tmp_root / "guide" / "src" / "verify.py")], check=True, cwd=tmp_root)

        tmp_site = tmp_root / "site"
        art_html = (tmp_site / "articles" / "reading-papers-with-ai" / "index.html").read_text(encoding="utf-8")
        assert "如何使用 AI 阅读一篇学术论文" in art_html
        assert "/risks/judgment/sources/" in art_html
        assert "/risks/judgment/long-context/" in art_html
        assert 'evidence.html#src-wal' not in art_html  # relative paths rewritten to ../../evidence/#src-wal
        assert "# 代码块里的 [wal] 不得被展开为引文链接" in art_html

        # Bidirectional backlinks appear on linked risks automatically
        sources_html = (tmp_site / "risks" / "judgment" / "sources" / "index.html").read_text(encoding="utf-8")
        assert "延伸专题指南" in sources_html and "/articles/reading-papers-with-ai/" in sources_html

        # Direct citation backlink appears on /evidence/#src-wal
        ev_html = (tmp_site / "evidence" / "index.html").read_text(encoding="utf-8")
        wal_block = ev_html.split('id="src-wal"', 1)[1].split("</article>", 1)[0]
        assert "/articles/reading-papers-with-ai/" in wal_block

        # Search bundle includes article + topicAliases
        data_js = (tmp_site / "data.js").read_text(encoding="utf-8")
        assert "reading-papers-with-ai" in data_js and "读论文 学术阅读" in data_js
        assert "/articles/reading-papers-with-ai/" in (tmp_site / "sitemap.xml").read_text(encoding="utf-8")


def main() -> int:
    test_custom_interconnected_collection()
    print("P3 registry & bidirectional relation checks PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
