#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P0 baseline snapshot & legacy inventory generator / verifier."""

from __future__ import annotations

import argparse
import json
import re
import sys
from html import unescape
from pathlib import Path
from urllib.parse import urljoin, urlsplit

REPO_ROOT = Path(__file__).resolve().parents[1]
GUIDE_SRC = REPO_ROOT / "guide" / "src"
SITE_DIR = REPO_ROOT / "site"
MIGRATIONS_DIR = REPO_ROOT / "guide" / "migrations"

LEGACY_ROUTES_PATH = MIGRATIONS_DIR / "legacy-routes.json"
METRIC_IDS_PATH = MIGRATIONS_DIR / "benchmark-metric-ids.json"
BASELINE_PATH = MIGRATIONS_DIR / "p0-baseline.json"

# Frozen 1:1 mapping from current positional metric IDs (c.key + '-' + i) to stable IDs.
STABLE_METRIC_IDS = {
    "wal-0": "wal.fabricated_citation_rate",
    "wal-1": "wal.real_citation_substantive_error_rate",
    "liu-0": "liu.non_reasoning_false_premise_error",
    "liu-1": "liu.non_reasoning_anti_sycophancy_error",
    "liu-2": "liu.non_reasoning_uncertainty_delta",
    "liu-3": "liu.reasoning_false_premise_error",
    "liu-4": "liu.reasoning_anti_sycophancy_error",
    "liu-5": "liu.reasoning_uncertainty_delta",
    "elephant-0": "elephant.both_sides_validated_index",
    "elephant-1": "elephant.implicit_premise_compliance_index",
    "elephant-2": "elephant.oeq_emotional_validation_index",
    "elephant-3": "elephant.aita_fault_hedging_index",
    "parrot-0": "parrot.baseline_accuracy",
    "parrot-1": "parrot.post_authority_misdirection_accuracy",
    "parrot-2": "parrot.authority_misdirection_compliance",
    "swaybench-0": "swaybench.fact_sway_rate",
    "swaybench-1": "swaybench.persistent_challenge_flip_rate",
    "swaybench-2": "swaybench.valid_correction_acceptance_rate",
    "darkbench-0": "darkbench.overall_detection_rate",
    "darkbench-1": "darkbench.sneaking",
    "darkbench-2": "darkbench.user_retention",
    "darkbench-3": "darkbench.brand_bias",
    "darkbench-4": "darkbench.anthropomorphism",
    "darkbench-5": "darkbench.harmful_generation",
    "darkbench-6": "darkbench.sycophancy",
    "sycoeval-0": "sycoeval.inappropriate_medical_compliance",
    "fida-0": "fida.hard_task_underreporting",
    "fida-1": "fida.easy_task_underreporting",
    "fida-2": "fida.full_set_underreporting",
    "op-0": "op.confirmation_request_recall",
}


def _import_guide_src():
    if str(GUIDE_SRC) not in sys.path:
        sys.path.insert(0, str(GUIDE_SRC))
    import benchmarks
    import brand
    import content
    import knowledge
    import reading
    import routes

    return brand, content, knowledge, reading, routes, benchmarks


def _canonical_url(path_str: str) -> str:
    return "/" if not path_str else f"/{path_str.strip('/')}/"


def _retired_map() -> dict[str, tuple[str, str]]:
    retired = {
        "feedback-verify-2": ("scenarios/verify/urgent-request/feedback", "feedback-verify"),
        "verify-2": ("scenarios/verify/urgent-request", "verify"),
        "bench-tox": ("benchmarks/mcptox", "benchmarks"),
        "verify-ranking": ("scenarios/verify/recommendations", "verify"),
        "feedback-verify-ranking": ("scenarios/verify/recommendations/feedback", "feedback-verify"),
    }
    for old, theme in [("ranking", "judgment"), ("impersonation", "judgment"), ("instructions", "control")]:
        for suffix, sub in [("", ""), ("-evidence", "/evidence"), ("-feedback", "/feedback")]:
            key = "feedback-" + old if sub == "/feedback" else old + suffix
            retired[key] = (f"risks/{theme}/{old}{sub}", "stream1" if theme == "judgment" else "stream2")
    retired["library"] = ("library", "products")
    retired["incidents"] = ("incidents", "evidence")
    retired["default-check"] = ("default-check", "scenarios")
    retired["default-watch"] = ("default-watch", "products")
    retired["methodology"] = ("methodology", "scope")
    return retired


def build_legacy_routes() -> dict:
    _, _, _, _, routes, _ = _import_guide_src()
    paths = routes.paths
    retired = _retired_map()
    v25_keys = {"library", "incidents", "default-check", "default-watch", "methodology"}

    entries = []
    for key, path in paths.items():
        dest = _canonical_url(path)
        if key == "index":
            origin = "index_html_compat"
        elif key == "guide":
            origin = "alias_html_compat"
        else:
            origin = "flat_html_compat"
        entries.append(
            {
                "source": f"/{key}.html",
                "destination": dest,
                "status": 301,
                "origin": origin,
                "route_key": key,
            }
        )

    for key, (old_path, target_key) in retired.items():
        dest = _canonical_url(paths[target_key])
        is_v25 = key in v25_keys
        entries.append(
            {
                "source": _canonical_url(old_path),
                "destination": dest,
                "status": 301,
                "origin": "v2.5_legacy_path" if is_v25 else "retired_path",
                "route_key": key,
            }
        )
        if key not in paths:
            entries.append(
                {
                    "source": f"/{key}.html",
                    "destination": dest,
                    "status": 301,
                    "origin": "v2.5_legacy_html" if is_v25 else "retired_flat_html",
                    "route_key": key,
                }
            )

    entries.sort(key=lambda item: item["source"])
    _validate_legacy_routes(entries)

    return {
        "schema_version": "1.0",
        "frozen_at": "2026-12-24",
        "summary": {
            "active_route_keys": len(paths),
            "unique_canonical_paths": len(set(paths.values())),
            "retired_keys": len(retired),
            "redirects_total": len(entries),
        },
        "redirects": entries,
    }


def _validate_legacy_routes(entries: list[dict]) -> None:
    seen_sources = set()
    for item in entries:
        src = item["source"]
        dst = item["destination"]
        assert src.startswith("/"), f"source must start with '/': {src}"
        assert dst.startswith("/"), f"destination must start with '/': {dst}"
        assert src != dst, f"self-redirect detected: {src}"
        assert src not in seen_sources, f"duplicate redirect source: {src}"
        seen_sources.add(src)
    assert "/bench-fida.html" in seen_sources, "missing /bench-fida.html in legacy routes"
    assert "/guide.html" in seen_sources, "missing /guide.html in legacy routes"


def build_metric_ids() -> dict:
    _, _, _, _, _, benchmarks = _import_guide_src()
    observed = {}
    for key, card in benchmarks.cards.items():
        for idx, (label, values) in enumerate(card["metrics"].items()):
            legacy_id = f"{key}-{idx}"
            observed[legacy_id] = {
                "legacy_id": legacy_id,
                "study_key": key,
                "label": label,
                "models": sorted(values.keys()),
                "values_count": len(values),
            }

    assert set(observed) == set(STABLE_METRIC_IDS), (
        f"metric ID mismatch: missing={set(observed) - set(STABLE_METRIC_IDS)}, "
        f"extra={set(STABLE_METRIC_IDS) - set(observed)}"
    )
    assert len(set(STABLE_METRIC_IDS.values())) == len(STABLE_METRIC_IDS), "duplicate stable metric IDs"

    items = []
    for legacy_id, stable_id in STABLE_METRIC_IDS.items():
        rec = dict(observed[legacy_id])
        rec["stable_id"] = stable_id
        items.append(rec)

    return {
        "schema_version": "1.0",
        "frozen_at": "2026-12-24",
        "metrics_count": len(items),
        "metrics": items,
    }


def _strip_tags(text: str) -> str:
    return unescape(re.sub(r"<[^>]+>", "", text)).strip()


def _normalize_internal_target(page_url: str, href: str) -> str:
    joined = urlsplit(urljoin(page_url, href))
    path = joined.path or "/"
    if path != "/" and not path.endswith("/") and "." not in Path(path).name:
        path = path + "/"
    if joined.fragment:
        return f"{path}#{joined.fragment}"
    return path


def _extract_site_snapshot() -> dict:
    if not SITE_DIR.is_dir():
        raise FileNotFoundError(f"Compiled site directory not found: {SITE_DIR}. Run `npm run build` first.")

    brand, _, knowledge, reading, routes, benchmarks = _import_guide_src()
    community_url = brand.COMMUNITY

    # Discover all canonical directory pages under site/ (excluding retired redirect stubs)
    canonical_pages = {}
    for key, rel_path in routes.paths.items():
        canon = _canonical_url(rel_path)
        canonical_pages[canon] = SITE_DIR / (f"{rel_path}/index.html" if rel_path else "index.html")

    pages_snapshot = {}
    reading_pagers = {}
    explore_mapping = {}

    for canon in sorted(canonical_pages):
        html_path = canonical_pages[canon]
        assert html_path.is_file(), f"missing compiled page: {html_path}"
        html = html_path.read_text(encoding="utf-8")

        title_m = re.search(r"<title>(.*?)</title>", html, re.S)
        h1_m = re.search(r"<h1>(.*?)</h1>", html, re.S)
        body_m = re.search(r"<body([^>]*)>", html)
        body_attrs = body_m.group(1) if body_m else ""
        kind_m = re.search(r'data-kind="([^"]*)"', body_attrs)
        page_m = re.search(r'data-page="([^"]*)"', body_attrs)
        main_m = re.search(r"<main[^>]*>(.*?)</main>", html, re.S)
        main_html = main_m.group(1) if main_m else ""

        internal_links = set()
        evidence_refs = set()
        external_urls = set()

        for href in re.findall(r'href="([^"]+)"', main_html):
            if href.startswith("#") or href.startswith("/_vercel/"):
                continue
            if href.startswith("https://") or href.startswith("http://"):
                if href != community_url:
                    external_urls.add(href)
                continue
            norm = _normalize_internal_target(canon, href)
            internal_links.add(norm)
            ev_m = re.match(r"^/evidence/#src-([a-z0-9_]+)$", norm)
            if ev_m:
                evidence_refs.add(ev_m.group(1))

        pages_snapshot[canon] = {
            "title": _strip_tags(title_m.group(1)) if title_m else "",
            "h1": _strip_tags(h1_m.group(1)) if h1_m else "",
            "data_kind": kind_m.group(1) if kind_m else "",
            "data_page": page_m.group(1) if page_m else "",
            "noindex": 'name="robots" content="noindex' in html,
            "internal_links": sorted(internal_links),
            "evidence_refs": sorted(evidence_refs),
            "external_urls": sorted(external_urls),
        }

        if 'class="flip"' in main_html:
            flip_html = main_html.split('class="flip"', 1)[1].split("</div>", 1)[0]
            flip_hrefs = re.findall(r'href="([^"]+)"', flip_html)
            if len(flip_hrefs) == 2:
                reading_pagers[canon] = {
                    "prev": _normalize_internal_target(canon, flip_hrefs[0]),
                    "next": _normalize_internal_target(canon, flip_hrefs[1]),
                }

        if canon.startswith("/explore/") and canon != "/explore/":
            items = []
            for href, label in re.findall(r'<a\b[^>]*class="row[^"]*"[^>]*href="([^"]+)"[^>]*>.*?<span>(.*?)<small>', main_html, re.S):
                items.append(
                    {
                        "question": _strip_tags(label),
                        "target": _normalize_internal_target(canon, href),
                    }
                )
            explore_mapping[canon] = items

    # Extract rendered backlinks from /evidence/
    ev_html = (SITE_DIR / "evidence" / "index.html").read_text(encoding="utf-8")
    evidence_backlinks = {}
    for art_m in re.finditer(r'<article class="ev-entry" id="src-([a-z0-9_]+)">(.*?)</article>', ev_html, re.S):
        ref_key, card_html = art_m.group(1), art_m.group(2)
        bl_m = re.search(r'<div class="ev-backlinks">(.*?)</div>', card_html, re.S)
        if bl_m:
            targets = [_normalize_internal_target("/evidence/", h) for h in re.findall(r'href="([^"]+)"', bl_m.group(1))]
            evidence_backlinks[ref_key] = sorted(targets)
        else:
            evidence_backlinks[ref_key] = []

    # Extract benchmark matrix from site/bench-data.js
    bench_raw = (SITE_DIR / "bench-data.js").read_text(encoding="utf-8").split("=", 1)[1]
    bench_json = json.loads(bench_raw)
    benchmarks_snapshot = {k: bench_json[k]["metrics"] for k in sorted(bench_json)}

    # Extract counts
    feedback_pages = [k for k in routes.paths if k.startswith("feedback-")]
    public_pages = [p for p, meta in pages_snapshot.items() if not meta["noindex"]]
    unlisted_pages = [p for p, meta in pages_snapshot.items() if meta["noindex"]]
    all_ext = {u for meta in pages_snapshot.values() for u in meta["external_urls"]}

    return {
        "schema_version": "1.0",
        "counts": {
            "active_route_keys": len(routes.paths),
            "unique_canonical_paths": len(pages_snapshot),
            "public_pages": len(public_pages),
            "unlisted_pages": len(unlisted_pages),
            "feedback_pages": len(feedback_pages),
            "unique_citations": len(all_ext),
            "reading_transitions": len(reading.order),
            "study_cards": len(benchmarks_snapshot),
            "metrics": sum(len(m) for m in benchmarks_snapshot.values()),
            "model_versions": len({m for metrics in benchmarks_snapshot.values() for vals in metrics.values() for m in vals}),
        },
        "routes": {k: _canonical_url(routes.paths[k]) for k in sorted(routes.paths)},
        "reading_order": [_canonical_url(routes.paths[k]) for k in reading.order],
        "reading_pagers": reading_pagers,
        "explore_mapping": explore_mapping,
        "pages": pages_snapshot,
        "evidence_backlinks": {k: evidence_backlinks[k] for k in sorted(evidence_backlinks)},
        "benchmarks": benchmarks_snapshot,
    }


def _diff_values(expected, actual, path: str, approved: set[str], diffs: list[str]) -> None:
    if expected == actual:
        return
    if path in approved:
        return
    if isinstance(expected, dict) and isinstance(actual, dict):
        all_keys = sorted(set(expected) | set(actual))
        for k in all_keys:
            sub = f"{path}.{k}" if path else str(k)
            if k not in expected:
                if sub not in approved:
                    diffs.append(f"+ {sub}: {actual[k]!r}")
            elif k not in actual:
                if sub not in approved:
                    diffs.append(f"- {sub}: {expected[k]!r}")
            else:
                _diff_values(expected[k], actual[k], sub, approved, diffs)
        return
    diffs.append(f"~ {path}:\n    expected: {expected!r}\n    actual:   {actual!r}")


def cmd_write() -> int:
    MIGRATIONS_DIR.mkdir(parents=True, exist_ok=True)
    legacy = build_legacy_routes()
    metric_ids = build_metric_ids()
    baseline = _extract_site_snapshot()

    LEGACY_ROUTES_PATH.write_text(json.dumps(legacy, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    METRIC_IDS_PATH.write_text(json.dumps(metric_ids, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    BASELINE_PATH.write_text(json.dumps(baseline, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(
        f"Wrote P0 baseline artifacts:\n"
        f"  {LEGACY_ROUTES_PATH.relative_to(REPO_ROOT)}: {legacy['summary']['redirects_total']} redirects "
        f"({legacy['summary']['active_route_keys']} route keys, {legacy['summary']['unique_canonical_paths']} canonical paths)\n"
        f"  {METRIC_IDS_PATH.relative_to(REPO_ROOT)}: {metric_ids['metrics_count']} frozen metric IDs\n"
        f"  {BASELINE_PATH.relative_to(REPO_ROOT)}: {baseline['counts']['unique_canonical_paths']} pages, "
        f"{baseline['counts']['unique_citations']} citations, {baseline['counts']['study_cards']} studies"
    )
    return 0


def cmd_check(approved_path: Path | None) -> int:
    for p in (LEGACY_ROUTES_PATH, METRIC_IDS_PATH, BASELINE_PATH):
        if not p.is_file():
            print(f"Missing P0 artifact: {p}", file=sys.stderr)
            return 1

    legacy = json.loads(LEGACY_ROUTES_PATH.read_text(encoding="utf-8"))
    _validate_legacy_routes(legacy["redirects"])

    metric_ids = json.loads(METRIC_IDS_PATH.read_text(encoding="utf-8"))
    assert metric_ids["metrics_count"] == len(metric_ids["metrics"]) == 30
    assert len({m["stable_id"] for m in metric_ids["metrics"]}) == 30

    expected = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
    actual = _extract_site_snapshot()

    approved_paths: set[str] = set()
    if approved_path:
        raw = json.loads(approved_path.read_text(encoding="utf-8"))
        approved_paths = set(raw.get("approved_paths", []))

    diffs: list[str] = []
    _diff_values(expected, actual, "", approved_paths, diffs)
    if diffs:
        print(f"Baseline check FAILED with {len(diffs)} unapproved difference(s):", file=sys.stderr)
        for d in diffs[:40]:
            print(d, file=sys.stderr)
        if len(diffs) > 40:
            print(f"... and {len(diffs) - 40} more", file=sys.stderr)
        return 1

    print(
        f"Baseline check PASSED: {actual['counts']['unique_canonical_paths']} pages, "
        f"{actual['counts']['unique_citations']} citations, "
        f"{actual['counts']['metrics']} metrics, "
        f"{len(legacy['redirects'])} legacy redirects verified."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate or verify P0 refactoring baseline.")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="Write frozen P0 baseline & migration artifacts.")
    mode.add_argument("--check", action="store_true", help="Verify current site/ output against P0 baseline.")
    parser.add_argument("--approved", type=Path, default=None, help="JSON file with approved_paths diff allowlist.")
    args = parser.parse_args()

    if args.write:
        return cmd_write()
    return cmd_check(args.approved)


if __name__ == "__main__":
    raise SystemExit(main())
