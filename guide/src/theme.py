# -*- coding: utf-8 -*-
"""Emit single-source CSS variables (css/tokens.css) and JS benchmark config (bench-config.js)."""

from __future__ import annotations

import json
from pathlib import Path

from loader import ContentStore


def emit_theme_assets(guide_dir: Path, out_dir: Path, store: ContentStore) -> None:
    tokens_path = guide_dir / "content" / "tokens.json"
    tokens = json.loads(tokens_path.read_text(encoding="utf-8"))

    css_lines = [":root {"]
    for k, v in tokens["colors"].items():
        css_lines.append(f"  --{k}: {v};")
    for k, v in tokens["fonts"].items():
        css_lines.append(f"  --font-{k}: {v};")
    for k, v in tokens["radii"].items():
        css_lines.append(f"  --radius-{k}: {v};")
    for k, v in tokens["containers"].items():
        css_lines.append(f"  --container-{k}: {v};")
    css_lines.append("}")

    css_dir = out_dir / "css"
    css_dir.mkdir(parents=True, exist_ok=True)
    (css_dir / "tokens.css").write_text("\n".join(css_lines) + "\n", encoding="utf-8")

    # Build stable metric ID maps & backward-compatible legacy aliases
    metric_aliases: dict[str, str] = {}
    stable_metric_ids: dict[str, dict[str, str]] = {}
    for b in store.benchmarks:
        bmap = stable_metric_ids.setdefault(b["id"], {})
        for m in b["metrics"]:
            bmap[m["label"]] = m["stable_id"]
            if m.get("legacy_id"):
                metric_aliases[m["legacy_id"]] = m["stable_id"]

    bench_cfg = {
        "brandName": store.book["brand"]["name"],
        "subtitle": store.book["brand"]["subtitle"],
        "theme": {
            **tokens["bench"]["canvas"],
            "sans": tokens["fonts"]["sans"],
        },
        "presets": tokens["bench"]["presets"],
        "colWidths": tokens["bench"]["colWidths"],
        "metricAliases": metric_aliases,
        "stableMetricIds": stable_metric_ids,
    }
    (out_dir / "bench-config.js").write_text(
        "window.guideBenchConfig=" + json.dumps(bench_cfg, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )
