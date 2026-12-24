#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Two-level reorder invariance test (model-level + isolated full-build regression)."""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
GUIDE_SRC = REPO_ROOT / "guide" / "src"


def test_model_level() -> None:
    if str(GUIDE_SRC) not in sys.path:
        sys.path.insert(0, str(GUIDE_SRC))
    import content
    import practice
    import reading

    valid_units = set(content.unit_by_slug)
    valid_products = set(content.product_by_slug)

    for u in content.units:
        assert len(u) == 4, f"expected 4-tuple for unit {u[0]}, got {len(u)}"
        assert isinstance(u[3], str) and u[3] in valid_units, f"invalid related_slug on {u[0]}: {u[3]!r}"

    for c in content.cases:
        slug, *_, risk_slugs, prod_slug = c
        assert all(isinstance(s, str) and s in valid_units for s in risk_slugs), (slug, risk_slugs)
        assert isinstance(prod_slug, str) and prod_slug in valid_products, (slug, prod_slug)
        assert slug in content.focus_map, f"missing focus_map for {slug}"
        assert all(isinstance(s, str) and s in valid_units for s in content.focus_map[slug]), (slug, content.focus_map[slug])

    for d in practice.drills:
        assert isinstance(d[7], str) and d[7] in valid_units, f"invalid drill unit slug: {d[7]!r}"

    for f, ch in enumerate(reading.chapters):
        for item in ch[5]:
            assert isinstance(item, tuple) and len(item) == 2, f"explore option must be (slug, text): {item!r}"
            target_slug, _ = item
            assert isinstance(target_slug, str) and target_slug in valid_units, (f, item)


def _extract_explore_links(html: str) -> dict[str, str]:
    links = {}
    for href, label in re.findall(r'<a class="row[^"]*" href="([^"]+)">.*?<span>(.*?)<small>', html, re.S):
        clean_label = re.sub(r"<[^>]+>", "", label).strip()
        links[clean_label] = href
    return links


def test_isolated_full_build() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_root = Path(tmp)
        shutil.copytree(REPO_ROOT / "guide", tmp_root / "guide")

        # Rewrite tmp/guide/src/content.py: swap identity & secrets, and reverse chapter 1 (judgment) units.
        content_file = tmp_root / "guide" / "src" / "content.py"
        ns: dict = {}
        exec(content_file.read_text(encoding="utf-8"), ns)
        units = list(ns["units"])
        assert units[0][0] == "identity" and units[1][0] == "secrets"
        units[0], units[1] = units[1], units[0]
        judgment = [u for u in units if u[1] == 1]
        judgment.reverse()
        reordered = [units[0], units[1]] + [u for u in units[2:] if u[1] == 0] + judgment + [u for u in units if u[1] == 2]

        src_text = content_file.read_text(encoding="utf-8")
        new_units_block = "units = [\n" + ",\n".join(repr(u) for u in reordered) + ",\n]\n"
        updated_text = re.sub(r"units = \[.*?\]\n", new_units_block, src_text, count=1, flags=re.S)
        assert updated_text != src_text, "failed to rewrite units in temp copy"
        content_file.write_text(updated_text, encoding="utf-8")

        subprocess.run([sys.executable, "-B", str(tmp_root / "guide" / "src" / "build.py")], check=True, cwd=tmp_root)
        subprocess.run([sys.executable, "-B", str(tmp_root / "guide" / "src" / "verify.py")], check=True, cwd=tmp_root)

        tmp_site = tmp_root / "site"

        # 1. Regression check: swapping identity & secrets must NOT swap explore targets.
        privacy_explore = _extract_explore_links((tmp_site / "explore" / "privacy" / "index.html").read_text(encoding="utf-8"))
        assert privacy_explore["删了姓名和电话，别人还能认出我吗？"].endswith("/risks/privacy/identity/"), privacy_explore
        assert privacy_explore["哪些材料哪怕自己“脱敏替换”了也不能传？"].endswith("/risks/privacy/secrets/"), privacy_explore

        # 2. Action page focus & practice backlinks must stay bound to the right risks.
        assert "/risks/privacy/identity/" in (tmp_site / "scenarios" / "upload" / "personal" / "index.html").read_text(encoding="utf-8")
        assert "/risks/privacy/secrets/" in (tmp_site / "scenarios" / "upload" / "restricted" / "index.html").read_text(encoding="utf-8")
        assert "/risks/privacy/identity/" in (tmp_site / "chapters" / "privacy" / "practice" / "a" / "index.html").read_text(encoding="utf-8")

        # 3. Reversing chapter 1 units must keep all 8 explore questions mapped to original risks.
        judgment_explore = _extract_explore_links((tmp_site / "explore" / "judgment" / "index.html").read_text(encoding="utf-8"))
        assert judgment_explore["引用看起来有 DOI 和案号，怎么查真伪和实质错误？"].endswith("/risks/judgment/sources/"), judgment_explore
        assert judgment_explore["长文交给 AI，它会漏掉关键条件吗？"].endswith("/risks/judgment/long-context/"), judgment_explore

        # 4. Risk page related links and scenario backlinks remain intact.
        sources_html = (tmp_site / "risks" / "judgment" / "sources" / "index.html").read_text(encoding="utf-8")
        assert "/risks/judgment/rights/" in sources_html
        assert "/scenarios/verify/" in sources_html and "/scenarios/publish/" in sources_html


def main() -> int:
    test_model_level()
    test_isolated_full_build()
    print("Reorder invariance checks PASSED (model-level + isolated full-build).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
