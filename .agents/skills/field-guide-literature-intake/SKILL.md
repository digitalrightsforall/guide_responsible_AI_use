---
name: field-guide-literature-intake
description: |
  Evaluate newly discovered academic papers, preprints, think-tank reports, or official
  regulations/standards for 《人机分寸指北》(guide/src/), archive qualified sources
  in reference/, propose concrete integration options with a mandatory human approval gate,
  and update the guide, /evidence/, /benchmarks/, and bidirectional validators.
  Use whenever the user shares a paper, arXiv/DOI link, PDF, report, or regulation and asks
  to assess, archive, or integrate it into this project.
license: MIT
metadata:
  version: "1.0.0"
---

# Field Guide Literature Intake & Integration SOP

Use this workflow whenever the user provides a new paper, preprint, think-tank report, or regulation/standard for **《人机分寸指北》** (`guide/src/`). This skill is tool-agnostic across Antigravity and Codex CLI: use whatever file-reading, web/PDF-fetching, and shell tools your current environment provides, and fail loud if a primary source cannot be accessed or verified.

---

## Core Non-Negotiables

1. **Zero Fabrication**: Never invent author initials, publication years, DOIs, sample sizes, model names, benchmark percentages, or legal clauses. Every claim written to `reference/` or `guide/src/` must come directly from the primary PDF or official page you inspected.
2. **Two-Tier Upstream/Downstream Discipline**:
   - Research and standards (`peer_reviewed`, `preprint`, `think_tank`, `policy_standard`) go into `reference/catalog.json` first (with `guide_integration`), then into `guide/src/` if approved as `cited`.
   - Non-research primary sources (`vendor` docs, `court` rulings/notices, `media` reports, and journal retraction notices) bypass `catalog.json` and only enter `guide/src/knowledge.py` + `evidence_meta.py` when directly cited in guide prose.
3. **Hard Human Approval Gate**: Never edit `reference/catalog.json`, `reference/notes/`, or `guide/src/` before presenting the Stage 3 assessment card and receiving explicit user approval.

---

## 5-Stage Workflow

### Stage 1: Pre-Check, Deduplication & Scope Gate

1. Read [`reference/SCOPE_AND_SCHEMA.md`](../../../reference/SCOPE_AND_SCHEMA.md) (`v2.0`) and the "选题边界与旧链接" section of [`docs/guide-maintenance.md`](../../../docs/guide-maintenance.md).
2. Deduplicate against:
   - `reference/catalog.json` (by DOI, URL, arXiv ID, or title)
   - `guide/src/knowledge.py` (`refs` keys and URLs)
   - `reference/research/round1-candidates.md` (to check if it was already screened as a candidate)
3. Classify the source under the **Two-Tier Boundary**:
   - `peer_reviewed` / `preprint` / `think_tank` / `policy_standard` → eligible for `reference/catalog.json`.
   - `vendor` / `court` / `media` / retraction notice → skip `catalog.json`; evaluate only whether it belongs in `guide/src/` prose + `/evidence/`.
4. Test **2026-12-22 editorial boundary tension**:
   - *In-scope*: general LLMs, tool-calling agents, and agentic systems where capability limits, interface/default design, or institutional context cause misuse or harm even without a malicious third party; plus personal digital-footprint exposure (`identity`), code/execution reliability, and publishing provenance/liability.
   - *Out-of-scope for guide prose*: third-party scams, exploit demos, CVE advisories, MCP tool-poisoning benchmarks, and generic cybersecurity. If a source falls outside guide scope but has already been downloaded or has research value, note that it should be `archived` or `out_of_scope` rather than forced into prose.

### Stage 2: Primary-Source Verification & Structured Extraction

1. Read the primary source (attached PDF, local file, arXiv/DOI page, or official regulation URL). If full text cannot be fetched or read in the current environment, state that explicitly and downgrade `verification.status` to `metadata_verified` or `official_page_verified` (never claim `primary_verified` without reading full text).
2. Extract:
   - Exact bibliographic metadata (`title`, `authors`, `published`, `year`, `era`, `venue`, `source_tier`, `doi`, `url`, `vendor_affiliated`).
   - Tested models (explicitly flag any Chinese models like DeepSeek, Qwen, Doubao, Kimi, GLM), sample size, task setup, and headline numbers.
   - Methodological caveats and boundary conditions (e.g., preprint status, `n=1` case studies, self-reported surveys, skewed cohorts, single-turn vs. multi-turn).
3. Assign **Dual-Axis Applicability** per `SCOPE_AND_SCHEMA.md`:
   - `model_applicability`: `tested_models_origin`, `tested_models_list`, `cn_model_transferability`, `rationale_zh/en`.
   - `socio_legal_applicability`: `study_geography`, `alignment`, `rationale_zh/en`.
4. Map against existing units and benchmarks by inspecting `guide/src/content.py` (`units`), `guide/src/knowledge.py` (`unit_docs`), and `guide/src/benchmarks.py` (`cards`).

### Stage 3: Integration Proposal & MANDATORY PAUSE

**STOP here. Do not modify repository files yet.** Present a structured decision brief to the user containing:

1. **Assessment Summary Table**: Title/authors, dedup result, `source_tier` & `vendor_affiliated`, primary/secondary theme, dual-axis rating, 2026-12-22 scope fit, and next available `REF-XXX` ID.
2. **Verified Key Findings & Caveats**: Exact numbers with table/section citations plus explicit limitations.
3. **2–3 Integration Options** for the user to choose from:
   - **Approach 1 (Full integration)**: Archive locally (`catalog.json` + optional PDF/note) + update specific target unit(s) in `guide/src/knowledge.py` (and optionally add a new `/benchmarks/` card if the paper provides comparable multi-model metrics).
   - **Approach 2 (Lightweight prose citation)**: Archive locally + add concise prose/evidence citation only (no new benchmark card).
   - **Approach 3 (Archive only / Out-of-scope / Escalate to new unit)**: Save as `archived` or `out_of_scope` in `reference/catalog.json`, OR recommend handing off to a new-chapter/unit creation workflow if the topic does not fit any of the existing 18 units.
4. **Local Artifact Confirmation**: Ask whether to download/copy the PDF into `reference/files/` and create a reading note in `reference/notes/` (recommended for P0 primary-verified papers).

Wait for explicit user confirmation before continuing to Stage 4.

### Stage 4: Execution (Upstream Archive + Downstream Guide Integration)

Read [`./references/field-guide-editing-map.md`](./references/field-guide-editing-map.md) before editing files so all touchpoints and invariants are respected.

1. **Upstream (`reference/`)** (for `peer_reviewed`, `preprint`, `think_tank`, `policy_standard`):
   - Download/save PDF to `reference/files/<slug>.pdf` if approved and verify it is a valid non-empty PDF (`%PDF-`); if download fails, fail loud and set `pdf_local: null`.
   - Write structured reading note `reference/notes/<slug>.md` with exact tables, section/page citations, caveats, and dual-axis mapping.
   - Add `REF-XXX` (and any `builds` / `challenges` edges in `links`) to `reference/catalog.json` with exact `guide_integration`.
   - Sync `reference/README.md` (overview counts, Section 2 master table, Section 3 local PDF/notes table).
2. **Downstream (`guide/src/`)** (only if approved as `cited`):
   - Add citation entry to `refs` in `guide/src/knowledge.py` and matching entry (`citation` + `brief`) to `ref_details` in `guide/src/evidence_meta.py`.
   - Update target unit(s) in `unit_docs` (`refs`, `mechanism`, `evidence`, and as appropriate `empirical_solutions` / `ineffective_note` / `benchmarks`). Keep plain, honest prose; consider running `.agents/skills/humanizer/SKILL.md` checks if writing substantial new narrative.
   - If adding a new benchmark card: register it in `routes.py` (`specs`), `benchmarks.py` (`measures` + `groups` + study count), and `verify.py` (`bench_slugs`, `len(cards)`, and spot-check assertions).

### Stage 5: Bidirectional Verification Gate

Run the unified build & verification command from the repository root after all edits; never report completion if any step fails or was skipped:

```bash
npm run build && npm test
```
(`npm run build` executes `python3 -B guide/src/build.py` to compile `site/`; `npm test` executes `python3 -B guide/src/verify.py && node scripts/validate-references.js`.)

Report the exact modified files, verified test counts (`pages`, `unique citations`, `study cards`, `Studies`, `guide_integration.status` breakdown), and any download gaps or limitations.
