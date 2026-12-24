# -*- coding: utf-8 -*-
"""Strict YAML + Markdown Frontmatter content loader and schema validator."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date as dt_date
from pathlib import Path
import re
from typing import Any

import yaml

LEVEL_TO_ZH = {"medium": "中", "high": "高", "critical": "极高"}
VALID_STATUSES = {"public", "unlisted", "draft", "retired"}
VALID_DEFENSE_KINDS = {"speedbump", "hybrid", "limit", "redline"}
VALID_EVIDENCE_KINDS = {"study", "warn", "policy"}
VALID_UPDATE_KINDS = {
    "Status change",
    "New risk",
    "New evidence",
    "New source",
    "Structure",
    "Design",
    "Release",
}


class UniqueKeySafeLoader(yaml.SafeLoader):
    """YAML SafeLoader that rejects duplicate mapping keys."""


def _construct_mapping(loader: UniqueKeySafeLoader, node: yaml.MappingNode, deep: bool = False):
    seen = set()
    for key_node, _ in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in seen:
            raise ValueError(f"Duplicate YAML key detected: {key!r} at line {key_node.start_mark.line + 1}")
        seen.add(key)
    return super(UniqueKeySafeLoader, loader).construct_mapping(node, deep=deep)


UniqueKeySafeLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    _construct_mapping,
)


def _load_yaml(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    return yaml.load(text, Loader=UniqueKeySafeLoader)


def _parse_markdown_doc(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"Markdown document missing YAML frontmatter: {path}")
    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        raise ValueError(f"Malformed YAML frontmatter closing delimiter in: {path}")
    fm_raw = parts[0][4:]
    body = parts[1].strip()
    meta = yaml.load(fm_raw, Loader=UniqueKeySafeLoader)
    if not isinstance(meta, dict):
        raise ValueError(f"Frontmatter must be a mapping: {path}")
    return meta, body


def _assert_keys(data: dict, required: set[str], allowed: set[str], ctx: str) -> None:
    if not isinstance(data, dict):
        raise ValueError(f"{ctx}: expected mapping, got {type(data).__name__}")
    keys = set(data.keys())
    missing = required - keys
    if missing:
        raise ValueError(f"{ctx}: missing required key(s): {sorted(missing)}")
    unknown = keys - allowed
    if unknown:
        raise ValueError(f"{ctx}: unknown key(s): {sorted(unknown)}")


def zh_num(n: int) -> str:
    """Convert positive integer (1..99) to Chinese numeral."""
    digits = "零一二三四五六七八九"
    if n <= 0 or n >= 100:
        return str(n)
    if n < 10:
        return digits[n]
    tens, ones = divmod(n, 10)
    prefix = "" if tens == 1 else digits[tens]
    return prefix + "十" + (digits[ones] if ones else "")


@dataclass
class ContentStore:
    guide_dir: Path
    book: dict
    chapters: list[dict]
    chapters_by_id: dict[str, dict]
    explore_groups: list[dict]
    mechanisms: dict[str, dict]
    risks: list[dict]
    risks_by_id: dict[str, dict]
    scenarios: list[dict]
    scenarios_by_id: dict[str, dict]
    tools: list[dict]
    tools_by_id: dict[str, dict]
    benchmarks: list[dict]
    benchmarks_by_id: dict[str, dict]
    benchmark_groups: list[dict]
    evidence_categories: list[dict]
    evidence_search_aliases: list[str]
    sources: dict[str, dict]
    pages: dict[str, dict]
    collections: list[dict]
    custom_entities: list[dict]
    spine_order: list[str]
    spine_risks: set[str]
    chapter_groups: list[list[str]]
    updates: list[dict]
    content_files: list[str]


_CACHE: dict[Path, ContentStore] = {}


def load_content(guide_dir: Path, use_cache: bool = True) -> ContentStore:
    guide_dir = guide_dir.resolve()
    if use_cache and guide_dir in _CACHE:
        return _CACHE[guide_dir]

    content_dir = guide_dir / "content"
    repo_root = guide_dir.parent

    # 1. book.yaml
    book_path = content_dir / "book.yaml"
    book = _load_yaml(book_path)
    _assert_keys(
        book,
        {"brand", "site_notice", "navigation", "chapters"},
        {"brand", "site_notice", "navigation", "scenario_order", "tool_order", "collections", "chapters"},
        "book.yaml",
    )
    _assert_keys(book["brand"], {"name", "subtitle", "english", "motto", "community"}, {"name", "subtitle", "english", "motto", "community"}, "book.brand")
    _assert_keys(book["site_notice"], {"tag", "text"}, {"tag", "text"}, "book.site_notice")
    _assert_keys(book["navigation"], {"primary", "resources"}, {"primary", "resources"}, "book.navigation")

    # 2. evidence/sources.yaml
    ev_data = _load_yaml(content_dir / "evidence" / "sources.yaml")
    _assert_keys(ev_data, {"categories", "sources"}, {"categories", "sources", "search_aliases"}, "evidence/sources.yaml")
    valid_cats = {c["id"] for c in ev_data["categories"]}
    for cat in ev_data["categories"]:
        _assert_keys(cat, {"id", "name", "filter_label"}, {"id", "name", "filter_label", "heading_override"}, f"evidence.category:{cat.get('id')}")
    for rkey, rmeta in ev_data["sources"].items():
        _assert_keys(rmeta, {"label", "url", "locator", "cat", "citation", "brief"}, {"label", "url", "locator", "cat", "citation", "brief"}, f"evidence.source:{rkey}")
        if rmeta["cat"] not in valid_cats:
            raise ValueError(f"evidence.source:{rkey} invalid cat {rmeta['cat']!r}")
    sources = ev_data["sources"]

    # 3. mechanisms.yaml
    mechanisms = _load_yaml(content_dir / "mechanisms.yaml")
    if not isinstance(mechanisms, dict):
        raise ValueError("mechanisms.yaml must be a mapping")
    for mk, mv in mechanisms.items():
        _assert_keys(mv, {"title", "intro", "rows", "note"}, {"title", "intro", "rows", "note"}, f"mechanisms.{mk}")
        for row in mv["rows"]:
            _assert_keys(row, {"source", "action", "outcome", "note", "conditional"}, {"source", "action", "outcome", "note", "conditional"}, f"mechanisms.{mk}.row")

    # 4. benchmarks/*.yaml & _groups.yaml
    groups_data = _load_yaml(content_dir / "benchmarks" / "_groups.yaml")
    _assert_keys(groups_data, {"groups"}, {"groups"}, "benchmarks/_groups.yaml")
    benchmarks_by_id: dict[str, dict] = {}
    for bp in sorted((content_dir / "benchmarks").glob("*.yaml")):
        if bp.name == "_groups.yaml":
            continue
        bdata = _load_yaml(bp)
        _assert_keys(
            bdata,
            {"id", "type", "status", "canonical_path", "path_segment", "risk", "ref", "label", "task", "title", "desc", "limit", "cols", "rows", "backlink_label", "metrics"},
            {"id", "type", "status", "canonical_path", "path_segment", "risk", "ref", "label", "task", "title", "desc", "limit", "cols", "rows", "backlink_label", "metrics"},
            str(bp.relative_to(content_dir)),
        )
        if bdata["type"] != "benchmark" or bdata["status"] not in VALID_STATUSES:
            raise ValueError(f"Invalid benchmark metadata in {bp}")
        if bdata["ref"] not in sources:
            raise ValueError(f"Benchmark {bdata['id']} references unknown ref {bdata['ref']!r}")
        if bdata["id"] in benchmarks_by_id:
            raise ValueError(f"Duplicate benchmark id: {bdata['id']}")
        for m in bdata["metrics"]:
            _assert_keys(m, {"stable_id", "legacy_id", "label", "values"}, {"stable_id", "legacy_id", "label", "values"}, f"benchmark.{bdata['id']}.metric")
        benchmarks_by_id[bdata["id"]] = bdata

    for g in groups_data["groups"]:
        _assert_keys(g, {"title", "studies"}, {"title", "studies"}, "benchmarks.group")
        for sk in g["studies"]:
            if sk not in benchmarks_by_id:
                raise ValueError(f"benchmarks/_groups.yaml references unknown study {sk!r}")

    # 5. risks/*.yaml
    risks_by_id: dict[str, dict] = {}
    risk_req = {
        "id", "type", "status", "canonical_path", "theme", "title", "level",
        "context", "defense_mode", "summary", "control", "first", "compare",
        "mechanism", "evidence", "empirical_solutions", "wisdom", "platform",
        "references", "related_risks",
    }
    risk_opt = {
        "ineffective_note", "mirror", "prompt", "skills", "hard_stop",
        "benchmarks", "mechanism_diagram", "search_aliases",
        "meta_axes", "rating_profile",
    }
    for rp in sorted((content_dir / "risks").glob("*.yaml")):
        rdata = _load_yaml(rp)
        _assert_keys(rdata, risk_req, risk_req | risk_opt, str(rp.relative_to(content_dir)))
        rid = rdata["id"]
        if rdata["type"] != "risk" or rdata["status"] not in VALID_STATUSES:
            raise ValueError(f"Invalid risk metadata in {rp}")
        if rid in risks_by_id:
            raise ValueError(f"Duplicate risk id: {rid}")
        if rdata["level"] not in LEVEL_TO_ZH:
            raise ValueError(f"Risk {rid}: invalid level {rdata['level']!r}")
        _assert_keys(rdata["defense_mode"], {"kind", "label"}, {"kind", "label"}, f"risk:{rid}.defense_mode")
        if rdata["defense_mode"]["kind"] not in VALID_DEFENSE_KINDS:
            raise ValueError(f"Risk {rid}: invalid defense_mode.kind")
        _assert_keys(rdata["compare"], {"mental", "system"}, {"mental", "system"}, f"risk:{rid}.compare")
        for ev in rdata["evidence"]:
            _assert_keys(ev, {"label", "kind", "desc", "ref"}, {"label", "kind", "desc", "ref"}, f"risk:{rid}.evidence")
            if ev["kind"] not in VALID_EVIDENCE_KINDS or ev["ref"] not in sources:
                raise ValueError(f"Risk {rid}: invalid evidence item {ev!r}")
        for sol in rdata["empirical_solutions"]:
            _assert_keys(sol, {"title", "desc"}, {"title", "desc"}, f"risk:{rid}.empirical_solutions")
        for rk in rdata["references"]:
            if rk not in sources:
                raise ValueError(f"Risk {rid}: unknown ref {rk!r}")
        if "mirror" in rdata:
            _assert_keys(rdata["mirror"], {"caption", "prompt", "dark", "dark_note", "healthy", "healthy_note"}, {"caption", "prompt", "dark", "dark_note", "healthy", "healthy_note"}, f"risk:{rid}.mirror")
        if "prompt" in rdata:
            _assert_keys(rdata["prompt"], {"title", "text"}, {"title", "text"}, f"risk:{rid}.prompt")
        for sk in rdata.get("skills", []):
            _assert_keys(sk, {"id", "desc"}, {"id", "desc"}, f"risk:{rid}.skills")
        if rdata.get("mechanism_diagram") and rdata["mechanism_diagram"] not in mechanisms:
            raise ValueError(f"Risk {rid}: unknown mechanism_diagram {rdata['mechanism_diagram']!r}")
        for bk in rdata.get("benchmarks", []):
            if bk not in benchmarks_by_id:
                raise ValueError(f"Risk {rid}: unknown benchmark {bk!r}")
        risks_by_id[rid] = rdata

    # Cross-check risk -> related_risks & benchmark -> risk
    for rid, rdata in risks_by_id.items():
        for rel in rdata["related_risks"]:
            if rel not in risks_by_id:
                raise ValueError(f"Risk {rid}: unknown related_risk {rel!r}")
    for bkey, bdata in benchmarks_by_id.items():
        if bdata["risk"] not in risks_by_id:
            raise ValueError(f"Benchmark {bkey}: unknown risk {bdata['risk']!r}")

    # 6. chapters/*.yaml ordered by book.chapters
    all_chapters_by_id: dict[str, dict] = {}
    ch_req = {
        "id", "type", "status", "canonical_path", "title", "question", "stream_name",
        "accent", "atlas_intro", "reading_minutes", "illustration", "illustration_alt",
        "plate", "plate_alt", "beats_heading", "lead", "story", "story_title", "ask",
        "takeaway_title", "takeaways", "boundary", "beats", "practice",
    }
    ch_opt = {"legacy_key"}
    for cp in sorted((content_dir / "chapters").glob("*.yaml")):
        cdata = _load_yaml(cp)
        _assert_keys(cdata, ch_req, ch_req | ch_opt, str(cp.relative_to(content_dir)))
        cid = cdata["id"]
        if cdata["type"] != "chapter" or cdata["status"] not in VALID_STATUSES:
            raise ValueError(f"Invalid chapter metadata in {cp}")
        if cid in all_chapters_by_id:
            raise ValueError(f"Duplicate chapter id: {cid}")
        for beat in cdata["beats"]:
            _assert_keys(
                beat,
                {"id", "short_title", "kicker", "title", "scene", "insight", "move", "related_risks"},
                {"id", "short_title", "kicker", "title", "scene", "insight", "move", "related_risks"},
                f"chapter:{cid}.beat",
            )
            for rr in beat["related_risks"]:
                if rr not in risks_by_id:
                    raise ValueError(f"Chapter {cid} beat {beat['id']}: unknown risk {rr!r}")
        p = cdata["practice"]
        _assert_keys(p, {"id", "title", "story", "options", "correct", "why", "how", "target_risk"}, {"id", "title", "story", "options", "correct", "why", "how", "target_risk"}, f"chapter:{cid}.practice")
        if p["target_risk"] not in risks_by_id:
            raise ValueError(f"Chapter {cid} practice target_risk unknown: {p['target_risk']!r}")
        all_chapters_by_id[cid] = cdata

    chapters: list[dict] = []
    seen_book_chapters: set[str] = set()
    for ch_entry in book["chapters"]:
        _assert_keys(ch_entry, {"id", "reading_order"}, {"id", "reading_order"}, "book.chapters[]")
        cid = ch_entry["id"]
        if cid not in all_chapters_by_id:
            raise ValueError(f"book.yaml references unknown chapter {cid!r}")
        if cid in seen_book_chapters:
            raise ValueError(f"Duplicate chapter in book.yaml: {cid!r}")
        seen_book_chapters.add(cid)
        chapters.append(all_chapters_by_id[cid])

    chapters_by_id = {c["id"]: c for c in chapters}
    for rid, rdata in risks_by_id.items():
        if rdata["theme"] not in chapters_by_id:
            raise ValueError(f"Risk {rid}: unknown theme {rdata['theme']!r}")

    # Enforce ADR-2 Static Site Single-Spine Constraint across book.yaml reading_order
    spine_order: list[str] = []
    spine_seen: set[str] = set()
    spine_risks: set[str] = set()
    chapter_groups: list[list[str]] = []
    for f_idx, ch_entry in enumerate(book["chapters"]):
        cid = ch_entry["id"]
        ch_key = f"chapter-{f_idx + 1}"
        ch_risks: list[str] = []
        for item in ch_entry["reading_order"]:
            if not isinstance(item, str) or ":" not in item:
                raise ValueError(f"reading_order entry must be 'type:id', got {item!r}")
            if item in spine_seen:
                raise ValueError(f"Static single-spine violation: duplicate entry {item!r} in book.yaml reading_order")
            spine_seen.add(item)
            etype, eid = item.split(":", 1)
            if etype == "chapter":
                if eid != cid:
                    raise ValueError(f"Chapter {cid} reading_order references mismatched chapter {eid!r}")
                spine_order.append(ch_key)
            elif etype == "risk":
                if eid not in risks_by_id:
                    raise ValueError(f"reading_order references unknown risk {eid!r}")
                spine_order.append(eid)
                spine_risks.add(eid)
                ch_risks.append(eid)
            else:
                raise ValueError(f"Unsupported reading_order entity type {etype!r} in {item!r}")
        chapter_groups.append(ch_risks)

    # Order risks list: spine order first, then any catalog-only risks deterministically by filename
    ordered_risks: list[dict] = []
    seen_risk_ids: set[str] = set()
    for grp in chapter_groups:
        for rid in grp:
            ordered_risks.append(risks_by_id[rid])
            seen_risk_ids.add(rid)
    for rid, rdata in risks_by_id.items():
        if rid not in seen_risk_ids:
            ordered_risks.append(rdata)

    # 7. explore.yaml
    explore_raw = _load_yaml(content_dir / "explore.yaml")
    _assert_keys(explore_raw, {"groups"}, {"groups"}, "explore.yaml")
    explore_groups: list[dict] = explore_raw["groups"]
    for eg in explore_groups:
        _assert_keys(eg, {"id", "canonical_path", "theme", "fear", "hint", "options"}, {"id", "canonical_path", "theme", "fear", "hint", "options"}, f"explore:{eg.get('id')}")
        if eg["theme"] not in chapters_by_id:
            raise ValueError(f"Explore group {eg['id']}: unknown theme {eg['theme']!r}")
        for opt in eg["options"]:
            _assert_keys(opt, {"question", "target_risk"}, {"question", "target_risk"}, f"explore:{eg['id']}.option")
            if opt["target_risk"] not in risks_by_id:
                raise ValueError(f"Explore group {eg['id']}: unknown target_risk {opt['target_risk']!r}")

    # 8. tools/*.yaml
    all_tools: dict[str, dict] = {}
    t_req = {"id", "type", "status", "canonical_path", "title", "subtitle", "advice", "checks", "exit_advice"}
    t_opt = {"extra_related_risks", "code_warning"}
    for tp in sorted((content_dir / "tools").glob("*.yaml")):
        tdata = _load_yaml(tp)
        _assert_keys(tdata, t_req, t_req | t_opt, str(tp.relative_to(content_dir)))
        tid = tdata["id"]
        if tdata["type"] != "tool" or tdata["status"] not in VALID_STATUSES:
            raise ValueError(f"Invalid tool metadata in {tp}")
        for chk in tdata["checks"]:
            _assert_keys(chk, {"title", "question"}, {"title", "question"}, f"tool:{tid}.check")
        for rk in tdata.get("extra_related_risks", []):
            if rk not in risks_by_id:
                raise ValueError(f"Tool {tid}: unknown extra_related_risk {rk!r}")
        if "code_warning" in tdata:
            _assert_keys(tdata["code_warning"], {"title", "body", "link_target", "link_label"}, {"title", "body", "link_target", "link_label"}, f"tool:{tid}.code_warning")
            if tdata["code_warning"]["link_target"] not in risks_by_id:
                raise ValueError(f"Tool {tid}: unknown code_warning.link_target")
        all_tools[tid] = tdata

    tools: list[dict] = []
    for tid in book.get("tool_order", []):
        if tid not in all_tools:
            raise ValueError(f"book.yaml tool_order references unknown tool {tid!r}")
        tools.append(all_tools[tid])
    for tid, tdata in all_tools.items():
        if tid not in book.get("tool_order", []):
            tools.append(tdata)
    tools_by_id = {t["id"]: t for t in tools}

    # 9. scenarios/*.yaml
    all_scenarios: dict[str, dict] = {}
    s_req = {"id", "type", "status", "canonical_path", "title", "subtitle", "question", "scene_alt", "steps", "related_risks", "product", "choices"}
    for sp in sorted((content_dir / "scenarios").glob("*.yaml")):
        sdata = _load_yaml(sp)
        _assert_keys(sdata, s_req, s_req, str(sp.relative_to(content_dir)))
        sid = sdata["id"]
        if sdata["type"] != "scenario" or sdata["status"] not in VALID_STATUSES:
            raise ValueError(f"Invalid scenario metadata in {sp}")
        if sdata["product"] not in tools_by_id:
            raise ValueError(f"Scenario {sid}: unknown product {sdata['product']!r}")
        for rr in sdata["related_risks"]:
            if rr not in risks_by_id:
                raise ValueError(f"Scenario {sid}: unknown related_risk {rr!r}")
        for ch in sdata["choices"]:
            _assert_keys(
                ch,
                {"key", "answer_path", "label", "verdict", "summary", "focus_risk", "has_feedback"},
                {"key", "answer_path", "label", "verdict", "summary", "focus_risk", "has_feedback", "actions", "extra_row", "custom_platform", "emergency"},
                f"scenario:{sid}.choice",
            )
            if ch["focus_risk"] not in risks_by_id:
                raise ValueError(f"Scenario {sid} choice {ch['key']}: unknown focus_risk {ch['focus_risk']!r}")
        all_scenarios[sid] = sdata

    scenarios: list[dict] = []
    for sid in book.get("scenario_order", []):
        if sid not in all_scenarios:
            raise ValueError(f"book.yaml scenario_order references unknown scenario {sid!r}")
        scenarios.append(all_scenarios[sid])
    for sid, sdata in all_scenarios.items():
        if sid not in book.get("scenario_order", []):
            scenarios.append(sdata)
    scenarios_by_id = {s["id"]: s for s in scenarios}

    # 10. pages/*.md
    pages: dict[str, dict] = {}
    p_req = {"id", "type", "status", "canonical_path", "title"}
    p_opt = {"nav_group", "references", "search_extra", "summary", "label", "cards", "decision_grid", "pocket_card", "scenario_prompts"}
    for mp in sorted((content_dir / "pages").glob("*.md")):
        meta, body = _parse_markdown_doc(mp)
        _assert_keys(meta, p_req, p_req | p_opt, str(mp.relative_to(content_dir)))
        pid = meta["id"]
        if meta["type"] != "page" or meta["status"] not in VALID_STATUSES:
            raise ValueError(f"Invalid page metadata in {mp}")
        meta.setdefault("nav_group", 4)
        meta.setdefault("references", [])
        meta.setdefault("search_extra", "")
        for rk in meta["references"]:
            if rk not in sources:
                raise ValueError(f"Page {pid}: unknown ref {rk!r}")
        meta["body_md"] = body
        pages[pid] = meta

    # 11. Optional on-demand Markdown collections declared in book.yaml (e.g. articles, cases, methods)
    collections: list[dict] = []
    custom_entities: list[dict] = []
    ce_req = {"id", "type", "status", "canonical_path", "title"}
    ce_opt = {"summary", "chapter", "related_risks", "references", "search_aliases", "nav_group", "kind_label"}
    for col in book.get("collections", []):
        _assert_keys(col, {"type", "dir", "section_title"}, {"type", "dir", "section_title", "kind_label", "nav_group"}, "book.collections[]")
        collections.append(col)
        col_dir = content_dir / col["dir"]
        if not col_dir.is_dir():
            continue
        for cp in sorted(col_dir.glob("*.md")):
            meta, body = _parse_markdown_doc(cp)
            _assert_keys(meta, ce_req, ce_req | ce_opt, str(cp.relative_to(content_dir)))
            if meta["type"] != col["type"] or meta["status"] not in VALID_STATUSES:
                raise ValueError(f"Invalid collection entity metadata in {cp}")
            for rr in meta.get("related_risks", []):
                if rr not in risks_by_id:
                    raise ValueError(f"Collection entity {meta['id']}: unknown risk {rr!r}")
            for rk in meta.get("references", []):
                if rk not in sources:
                    raise ValueError(f"Collection entity {meta['id']}: unknown ref {rk!r}")
            meta["body_md"] = body
            meta["collection"] = col
            custom_entities.append(meta)

    # 12. Optional structured update log (updates.yaml)
    updates: list[dict] = []
    updates_path = content_dir / "updates.yaml"
    if updates_path.is_file():
        upd_raw = _load_yaml(updates_path)
        _assert_keys(upd_raw, {"updates"}, {"updates"}, "updates.yaml")
        if not isinstance(upd_raw["updates"], list):
            raise ValueError("updates.yaml: 'updates' must be a list")
        prev_date = ""
        for idx, item in enumerate(upd_raw["updates"]):
            ctx = f"updates.yaml[{idx}]"
            _assert_keys(item, {"date", "kind", "summary"}, {"date", "kind", "summary", "summary_en", "entities", "refs"}, ctx)
            raw_date = item["date"]
            if isinstance(raw_date, dt_date):
                dstr = raw_date.isoformat()
            elif isinstance(raw_date, str):
                dstr = raw_date.strip()
            else:
                raise ValueError(f"{ctx}: invalid date type {type(raw_date).__name__}")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", dstr):
                raise ValueError(f"{ctx}: date must be YYYY-MM-DD, got {dstr!r}")
            if prev_date and dstr > prev_date:
                raise ValueError(f"{ctx}: updates must be sorted reverse-chronologically ({dstr} > {prev_date})")
            prev_date = dstr
            if item["kind"] not in VALID_UPDATE_KINDS:
                raise ValueError(f"{ctx}: invalid kind {item['kind']!r}")
            if not isinstance(item["summary"], str) or not item["summary"].strip():
                raise ValueError(f"{ctx}: summary must be non-empty string")
            entities_list = item.get("entities", [])
            if not isinstance(entities_list, list) or not all(isinstance(e, str) and ":" in e for e in entities_list):
                raise ValueError(f"{ctx}: entities must be list of 'type:id' strings")
            refs_list = item.get("refs", [])
            if not isinstance(refs_list, list):
                raise ValueError(f"{ctx}: refs must be a list")
            for rk in refs_list:
                if rk not in sources:
                    raise ValueError(f"{ctx}: unknown ref {rk!r}")
            updates.append(
                {
                    "date": dstr,
                    "kind": item["kind"],
                    "summary": item["summary"].strip(),
                    "summary_en": (item.get("summary_en") or "").strip(),
                    "entities": list(entities_list),
                    "refs": list(refs_list),
                }
            )

    # Collect relative paths of all content files for manifest fingerprinting
    content_files = sorted(
        str(p.relative_to(repo_root).as_posix())
        for p in content_dir.rglob("*")
        if p.is_file() and (p.suffix in (".yaml", ".md"))
    )

    store = ContentStore(
        guide_dir=guide_dir,
        book=book,
        chapters=chapters,
        chapters_by_id=chapters_by_id,
        explore_groups=explore_groups,
        mechanisms=mechanisms,
        risks=ordered_risks,
        risks_by_id=risks_by_id,
        scenarios=scenarios,
        scenarios_by_id=scenarios_by_id,
        tools=tools,
        tools_by_id=tools_by_id,
        benchmarks=[benchmarks_by_id[k] for k in sorted(benchmarks_by_id)],
        benchmarks_by_id=benchmarks_by_id,
        benchmark_groups=groups_data["groups"],
        evidence_categories=ev_data["categories"],
        evidence_search_aliases=list(ev_data.get("search_aliases", [])),
        sources=sources,
        pages=pages,
        collections=collections,
        custom_entities=custom_entities,
        spine_order=spine_order,
        spine_risks=spine_risks,
        chapter_groups=chapter_groups,
        updates=updates,
        content_files=content_files,
    )
    if use_cache:
        _CACHE[guide_dir] = store
    return store
