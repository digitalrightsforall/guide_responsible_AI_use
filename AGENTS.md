# Project Agent Guide (`skill-4-responsible-AI-use`)

This repository develops **《人机分寸指北》 (A Field Guide to Safe and Responsible AI Use)** and its upstream research & standards registry (`reference/`). Both **Antigravity** and **OpenAI Codex CLI** load this file automatically; keep it concise and always defer to the canonical docs below.

## Repository Architecture

- **Guide Source (`guide/`)**:
  - [`guide/src/`](guide/src/): Python generator & verifier modules (`build.py`, `verify.py`, `knowledge.py`, `evidence_meta.py`, `content.py`, `stream_guides.py`, `benchmarks.py`, `routes.py`, etc.).
  - [`guide/assets/`](guide/assets/): Hand-authored CSS, JS, and SVG/WebP assets copied into `site/` on build.
  - [`guide/data/`](guide/data/): Structured probe data (`default-watch.json`).
- **Compiled Output (`site/`)**: Built by `npm run build` (`python3 -B guide/src/build.py`), deployed to GitHub Pages and Vercel (`https://rai.putongren.org`). **Never edit generated HTML or copied bundles under `site/` directly**—always edit `guide/src/`, `guide/assets/`, or `guide/data/` and rebuild.
- **Legacy v2.5 Archive**: The earlier 44-skill `SKILL.md` library and 31-incident database are permanently archived on Git tag `v2.5-legacy` (branch `archive/v2.5-legacy`). Root legacy URLs (`library.html`, `incidents.html`, `default-check.html`, `default-watch.html`, `methodology.html`) are preserved as client redirects via `guide/src/routes.py`.

## Canonical Sources of Truth

- **Editorial scope, routing & maintenance**: [`docs/guide-maintenance.md`](docs/guide-maintenance.md) (editorial scope, routing & topic boundary)
- **Visual & UX baseline**: [`DESIGN.md`](DESIGN.md)
- **Literature registry scope & two-tier schema**: [`reference/SCOPE_AND_SCHEMA.md`](reference/SCOPE_AND_SCHEMA.md) (`v2.0`)
- **Documentation index & archives**: [`docs/README.md`](docs/README.md)

## Two-Tier Literature / Evidence Boundary

- **Upstream archive (`reference/catalog.json` + `files/` + `notes/`)**: Stores 4 research/standard tiers (`peer_reviewed`, `preprint`, `think_tank`, `policy_standard`), including `cited`, `archived`, and `out_of_scope` entries.
- **Downstream reader index (`site/evidence/`)**: Maintained in `guide/src/knowledge.py` (`refs`) and `guide/src/evidence_meta.py` (`ref_details`). Strictly **cited-only** across 6 categories (`peer`, `preprint`, `law`, `court`, `vendor`, `media`). Non-research primary sources (`vendor`, `court`, `media`, and journal retraction notices like `bmj`/`frontiers`) bypass `catalog.json`.

## Mandatory Verification Commands

- After any change under `guide/` or `reference/` or `scripts/`:
  ```bash
  npm run build && npm test
  ```
  (`npm run build` compiles `guide/` → `site/`; `npm test` runs `python3 -B guide/src/verify.py && node scripts/validate-references.js` to verify site routing, citations, benchmark cards, and bidirectional reference consistency.)
- Local preview:
  ```bash
  npm run serve
  ```

## Project-Local Skills (`.agents/skills/`)

- **`field-guide-literature-intake`** (`.agents/skills/field-guide-literature-intake/SKILL.md`): Evaluate, archive, and integrate newly discovered papers, preprints, reports, or official standards into `reference/` and `guide/src/` with a mandatory human-approval gate.
- **`humanizer`** (`.agents/skills/humanizer/SKILL.md`): Remove AI-sounding prose patterns when polishing guide copy.
