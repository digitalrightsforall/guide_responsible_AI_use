# -*- coding: utf-8 -*-
"""Jinja2 template rendering engine and inline formatting helpers."""

from __future__ import annotations

import re
from html import escape
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape
import markdown as md_lib
from markupsafe import Markup

from brand import COMMUNITY, COMPASS, ENGLISH, MOTTO, NAME, SITE_NOTICE_TAG, SITE_NOTICE_TEXT, SUBTITLE
from content import cases, products, streams, units
from knowledge import refs, unit_docs
from loader import load_content
from routes import canonical_url, kind, kind_code, url

LEVEL_TO_EN = {"中": "medium", "高": "high", "极高": "critical"}

GUIDE_DIR = Path(__file__).resolve().parent.parent
_store = load_content(GUIDE_DIR)

_NAV_LABELS = {
    "contents": "全书目录",
    "scenarios": "生活场景",
    "atlas": "风险图谱",
    "products": "产品检查",
    "benchmarks": "测评对照",
    "evidence": "证据库",
    "about": "关于指南",
}


def inline_code(text: str) -> str:
    return re.sub(r"`([^`<>\n]+)`", r"<code>\1</code>", text)


def format_inline_refs(text: str, ref_keys: list[str] | None = None) -> Markup:
    keys = ref_keys or []
    idx_map = {k: str(idx + 1) for idx, k in enumerate(keys)}

    def repl(m):
        k = m.group(1)
        if k in refs:
            n = idx_map.get(k, k)
            label = refs[k][0]
            return f'<sup><a href="/evidence/#src-{k}" title="在证据库查看引文与摘要：{label}">[{n}]</a></sup>'
        return m.group(0)

    rendered = inline_code(text)
    parts = re.split(r"(<pre\b[^>]*>.*?</pre>|<code>.*?</code>)", rendered, flags=re.S)
    for idx in range(0, len(parts), 2):
        parts[idx] = re.sub(r"\[([a-z0-9_]+)\]", repl, parts[idx])
    return Markup("".join(parts))


def render_markdown(md_text: str, ref_keys: list[str] | None = None) -> Markup:
    html_body = md_lib.markdown(md_text, extensions=["fenced_code", "tables"])
    return format_inline_refs(html_body, ref_keys)


def route_href(k: str) -> str:
    key, sep, fragment = k.partition("#")
    return canonical_url(key) + sep + fragment


def row_data(k: str, title: str, sub: str = "") -> dict:
    base_key = k.split("#")[0]
    tag = kind(base_key)
    kcode = kind_code(base_key)
    badge = tag if tag != "指南" else ""
    severity = ""
    if kcode == "risk" and base_key in unit_docs and sub:
        level_zh = unit_docs[base_key]["level"]
        severity = LEVEL_TO_EN.get(level_zh, level_zh)
        badge = f"{level_zh}风险"
        sub = sub.replace(" · " + level_zh + "风险", "")
    return {
        "href": route_href(k),
        "tag": tag,
        "kind_code": kcode,
        "badge": badge,
        "severity": severity,
        "title": title,
        "sub": sub,
    }


def related_rows(slugs: list[str]) -> list[dict]:
    from content import unit_by_slug

    return [
        row_data(
            s,
            unit_by_slug[s][2],
            streams[unit_by_slug[s][1]] + " · " + unit_docs[s]["context"] + " · " + unit_docs[s]["level"] + "风险",
        )
        for s in slugs
    ]


def cite_data(ref_key: str) -> dict:
    name, ext_url, loc = refs[ref_key]
    return {
        "key": ref_key,
        "name": name,
        "url": ext_url,
        "locator": loc,
        "ev_href": f"/evidence/#src-{ref_key}",
    }


def build_chrome(k: str, page_title: str, nav_idx: int) -> dict:
    home = k == "index"
    nav_list = [
        ("index", "首页"),
        ("scenarios", "生活场景"),
        ("atlas", "风险图谱"),
        ("products", "产品检查"),
        ("about", "关于指南"),
        ("contents", "全书目录"),
        ("benchmarks", "测评对照"),
    ]
    active = "evidence" if k == "evidence" else nav_list[nav_idx][0]
    if k.startswith("feedback-"):
        active = "scenarios" if k[9:].split("-")[0] in {c[0] for c in cases} else "atlas"

    nav_cfg = _store.book["navigation"]

    def nav_item(nk: str) -> dict:
        state = ""
        if nk == active:
            state = "page" if k == nk else "location"
        return {
            "key": nk,
            "href": route_href(nk),
            "label": _NAV_LABELS[nk],
            "active": nk == active,
            "aria_current": state,
        }

    primary_nav = [nav_item(nk) for nk in nav_cfg["primary"]]
    resource_nav = [nav_item(nk) for nk in nav_cfg["resources"]]

    trail = [("index", "首页")]
    if nav_idx and k != nav_list[nav_idx][0] and k not in ("recovery", "evidence"):
        trail.append(nav_list[nav_idx])
    base = k.removesuffix("-evidence")
    for u in units:
        if base == u[0]:
            trail.append(("stream" + str(u[1]), streams[u[1]]))
            if k != base:
                trail.append((base, "风险正文"))
    if k.startswith("feedback-"):
        trail = [("index", "首页"), nav_list[1 if active == "scenarios" else 2]]
    for c in cases:
        if k.startswith(c[0] + "-"):
            trail.append((c[0], c[1]))
    if k.startswith("practice-"):
        ch_num = int(k.split("-")[1])
        trail.append(("chapter-" + str(ch_num), streams[ch_num - 1]))
        if k.endswith(("-a", "-b")):
            trail.append((k[:-2], "情境练习"))
    if k.startswith("concern-"):
        trail.append(("explore", "按风险探索"))

    trail_links = [{"href": route_href(tk), "label": tl} for tk, tl in trail]

    def footgroup(title: str, items: list[tuple[str, str]]) -> dict:
        return {
            "title": title,
            "items": [
                {"href": route_href(fk), "label": fl, "current": fk == k}
                for fk, fl in items
            ],
        }

    extra_about_pages = [
        (pid, pmeta["title"])
        for pid, pmeta in _store.pages.items()
        if pid not in {"about", "scope", "appendix", "workshops", "recovery", "finish"} and pmeta["status"] == "public"
    ]
    footer_groups = [
        footgroup("阅读与探索", [("contents", _NAV_LABELS["contents"]), ("scenarios", _NAV_LABELS["scenarios"]), ("explore", "按风险排查")]),
        footgroup("工具与资料", [(nk, _NAV_LABELS[nk]) for nk in nav_cfg["resources"]]),
        footgroup("关于与参与", [("about", "关于指南"), ("scope", "评定方法"), ("workshops", "参与共创"), ("appendix", "专业附录")] + extra_about_pages),
    ]

    full_title = f"{NAME}｜{SUBTITLE}" if home else f"{page_title}｜{NAME}"
    layout_mode = (
        "home"
        if home
        else "wide"
        if k in ("scenarios", "guide", "products")
        else "evidence"
        if k == "evidence"
        else "benchmarks"
        if k == "benchmarks"
        else "prose"
    )
    return {
        "home": home,
        "page_key": k,
        "page_kind": kind_code(k),
        "layout_mode": layout_mode,
        "printable": "pocket" if k == "finish" else "",
        "canonical": canonical_url(k),
        "full_title": full_title,
        "brand_name": NAME,
        "brand_subtitle": SUBTITLE,
        "brand_english": ENGLISH,
        "brand_motto": MOTTO,
        "community_url": COMMUNITY,
        "compass_svg": Markup(COMPASS),
        "site_notice": {"tag": SITE_NOTICE_TAG, "text": SITE_NOTICE_TEXT},
        "primary_nav": primary_nav,
        "resource_nav": resource_nav,
        "trail": trail_links,
        "footer_groups": footer_groups,
        "noindex": _store.pages.get(k, {}).get("status") == "unlisted" or k == "recovery",
    }


env = Environment(
    loader=FileSystemLoader(str(GUIDE_DIR / "templates")),
    autoescape=select_autoescape(["html", "xml"]),
    trim_blocks=True,
    lstrip_blocks=True,
)
env.filters["inline_refs"] = format_inline_refs
env.filters["inline_code"] = lambda s: Markup(inline_code(s))
env.filters["md"] = render_markdown
env.globals["route_href"] = route_href
env.globals["row_data"] = row_data
env.globals["related_rows"] = related_rows
env.globals["cite_data"] = cite_data


def render_template(_template_name: str, _page_key: str, _page_title: str, _nav_idx: int = 1, **ctx) -> str:
    chrome = build_chrome(_page_key, _page_title, _nav_idx)
    tpl = env.get_template(_template_name)
    html = tpl.render(chrome=chrome, **ctx)
    # Extract meta description from first <p class="intro"> if not explicitly provided
    meta_desc = ctx.get("meta_desc")
    if not meta_desc:
        intro = re.search(r'<p class="intro">(.*?)</p>', html, re.S)
        meta_desc = (re.sub(r"<[^>]+>", "", intro.group(1)).strip() if intro else "") or (
            SUBTITLE + "。从信息、信任和授权三个角度，判断何时核验、何时接手。"
        )
    meta_desc = escape(meta_desc[:145])
    return html.replace("__META_DESC__", meta_desc, 1)
