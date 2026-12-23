# Contributing to 《人机分寸指北》 (A Field Guide to Safe and Responsible AI Use)

Thank you for your interest in contributing! This repository maintains **《人机分寸指北》**, a plain-language, evidence-backed field guide for everyday users and knowledge workers using LLMs and AI Agents, alongside an upstream research & standards registry (`reference/`).

*(Note: If you are looking for the earlier `SKILL.md` skills catalog & incidents database from v2.5, please inspect Git tag `v2.5-legacy` / branch `archive/v2.5-legacy`.)*

---

## 1. Editorial & Evidence Principles

Before submitting any content, benchmark, or literature update, please review:
- **Editorial Scope & Routing**: [`docs/guide-maintenance.md`](docs/guide-maintenance.md) (editorial scope, routing & topic boundary)
- **Visual & Writing Baseline**: [`DESIGN.md`](DESIGN.md)
- **Upstream Literature Scope & Schema**: [`reference/SCOPE_AND_SCHEMA.md`](reference/SCOPE_AND_SCHEMA.md) (`v2.0`)

Core non-negotiables:
1. **Zero Fabrication**: All statistics, judicial rulings, model comparisons, and legal clauses must come directly from inspected primary sources. Separate court holdings, pending litigation claims, vendor disclosures, peer-reviewed findings, and preprints (explicitly labeled as preprints).
2. **Everyday Topic Boundary**: Cover LLMs, tool-calling agents, and agentic systems where capability limits, defaults, or UX design can cause misuse or harm even without a malicious third party. Exclude third-party fraud/scam tutorials, exploit demos, CVE advisories, and generic cybersecurity.
3. **Never Edit Generated HTML**: `site/` is gitignored and built automatically in cloud CI/CD (Vercel & GitHub Pages). Do not manually edit HTML or bundles under `site/`. Always edit source modules under `guide/src/`, `guide/assets/`, or `guide/data/` and rebuild locally via `npm run build` for preview.

---

## 2. Where to Edit

| Contribution Area | Source Files |
| :--- | :--- |
| **Main Narrative Chapters** | `guide/src/stream_guides.py`, `guide/src/reading.py` |
| **Risk Units & Evidence** | `guide/src/knowledge.py` (`refs`, `unit_docs`), `guide/src/evidence_meta.py` (`ref_details`), `guide/src/evidence_lib.py` |
| **Everyday Scenarios & Tool Checklists** | `guide/src/content.py`, `guide/src/build.py`, `guide/src/practice.py`, `guide/data/default-watch.json` |
| **Benchmark Study Cards** | `guide/src/benchmarks.py`, `guide/src/routes.py` (`specs`), `guide/assets/bench.js` |
| **Layout, Styling & Illustrations** | `guide/src/layout.py`, `guide/src/plates.py`, `guide/assets/*.css`, `guide/assets/art/*.svg` |
| **Upstream Research Registry** | `reference/catalog.json`, `reference/README.md`, `reference/notes/`, `reference/files/` |

---

## 3. Two-Tier Literature & Evidence Workflow

1. **Research & Official Standards** (`peer_reviewed`, `preprint`, `think_tank`, `policy_standard`): Register in `reference/catalog.json` first with `guide_integration` metadata, archive reading notes in `reference/notes/`, and if cited in prose, add matching entries to `guide/src/knowledge.py` (`refs`) and `guide/src/evidence_meta.py` (`ref_details`).
2. **Non-Research Primary Sources** (`vendor` documentation, `court` rulings/notices, `media` reports, and retraction notices): Bypass `reference/catalog.json` and add directly to `guide/src/knowledge.py` and `guide/src/evidence_meta.py` when cited in guide prose.

---

## 4. Verification & Pull Request Workflow

1. **Fork & Branch** from `main`.
2. Make edits under `guide/` and/or `reference/`.
3. Build and run all automated verification gates from the repository root:
   ```bash
   npm run build && npm test
   ```
   This builds `site/` from `guide/`, runs `python3 -B guide/src/verify.py` (page reachability, citation consistency, benchmark assertions, editorial invariants), and runs `node scripts/validate-references.js` (bidirectional schema integrity across `reference/` and `guide/src/`).
4. Preview locally via `npm run serve` (`http://localhost:3000`).
5. Submit a Pull Request describing the source evidence, modified units/pages, and verification output.
