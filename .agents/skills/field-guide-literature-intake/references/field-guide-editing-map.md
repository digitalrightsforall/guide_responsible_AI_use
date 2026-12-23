# Field Guide & Reference Editing Map

On-demand engineering reference for `field-guide-literature-intake`. Check exact file touchpoints and invariants here before modifying files.

---

## 1. File Touchpoint Matrix

| Action Approved | Files to Update |
| :--- | :--- |
| **`archived` or `out_of_scope`** (no guide prose) | `reference/catalog.json`, `reference/README.md`, optional `reference/files/<slug>.pdf` & `reference/notes/<slug>.md` |
| **`cited` (prose + `/evidence/` only)** | Above `reference/` files + `guide/src/knowledge.py` (`refs` + target `unit_docs`) + `guide/src/evidence_meta.py` (`ref_details`) |
| **`cited` (+ new `/benchmarks/` study card)** | All of the above + `guide/src/routes.py` (`specs`) + `guide/src/benchmarks.py` (`measures`, `groups`, count text) + `guide/src/verify.py` (`bench_slugs`, `len(cards)`, assertions) |
| **Non-research primary source** (`vendor`, `court`, `media`, retraction) | Bypass `reference/catalog.json`; update `guide/src/knowledge.py` + `evidence_meta.py` directly when cited in prose |

---

## 2. Reading Note Structure (`reference/notes/<slug>.md`)

Follow the structure used in `reference/notes/yang-et-al-2026-fida-bench-deviation-disclosure.md`:
1. **文献基本元数据**: `REF-XXX` + status/site key, full title, authors & affiliations, date & venue/arXiv/DOI, `source_tier` & `vendor_affiliated`, official URL, local PDF link.
2. **核心研究问题与方法**: Design, sample/tasks, key definitions.
3. **全文核心实证数据**: Markdown tables with exact section/table/page references (explicitly noting Chinese models and control conditions).
4. **双轴适用性与向新版指南的落地映射**: `model_applicability`, `socio_legal_applicability`, target `unit_docs` (`execution`, `identity`, etc.), and explicit limitations/caveats.

---

## 3. Proven Engineering Invariants & Pitfalls

1. **No bare `[token]` brackets in guide prose**:
   - `guide/src/verify.py` runs `assert not re.search(r'\[[a-z][a-z0-9_]{1,}\]', main_html)`.
   - Only use `[key]` for registered citation keys in `knowledge.py` `refs` (e.g., `[fida]`, `[mass_profiling]`). Never write bracketed lowercase/underscore identifiers like `[some_tag]` in narrative text.
2. **Strict `refs` ↔ `ref_details` ↔ HTML equality**:
   - `verify.py` asserts `set(refs) == set(ref_details)` and `external == {v[1] for v in refs.values()}`.
   - Every entry added to `refs` MUST actually be referenced in at least one rendered page (`unit_docs[slug]['refs']` or `benchmarks`), and every external `https://` URL rendered in guide HTML MUST belong to `refs` (except the community footer link).
3. **`benchmarks.py` & `bench.js` rules**:
   - **Skip `'—'` (unmeasured) cells** in `measures()`: only call `put(metric, model, val)` when `val != '—'`. Do not insert `'—'` into `metrics`, otherwise `/benchmarks/` will treat `'—'` as a measured value instead of `no-result`.
   - **Normalize model names** to match existing entries across cards (e.g., `Claude Opus 5.5`, `Qwen 3.8 Max`, `DeepSeek V4.1 Flash`, `GPT-6.1 Sol`, `Gemini 4 Argon`) so cross-study comparison on `/benchmarks/` merges rows cleanly.
   - **Never reorder or reuse existing metric indices** in `benchmarks.py` for existing studies (URL share links use `<key>-<index>`).
4. **`verify.py` sync when adding a benchmark card**:
   - Add the unit slug to `bench_slugs` (or `verify.py` will fail `assert ('<table>' in s) == (slug in bench_slugs)`).
   - Increment `len(cards)==...` and add spot-check assertions verifying key metrics and `'src-<key>' in read(slug)`.
5. **Two-tier bidirectional validator (`scripts/validate-references.js`)**:
   - Automatically parses `guide/src/knowledge.py` (`refs`) and `guide/src/evidence_meta.py` (`ref_details` `'cat'`).
   - Enforces that every `cited` `REF-XXX` has valid `site_keys` and `guide_units`, non-cited studies have `site_keys: []`, and every non-exception (`bmj`, `frontiers`) `peer` / `preprint` / `law` entry in `evidence_meta.py` is registered in `reference/catalog.json`.
   - `verification.status` must be one of `primary_verified`, `official_page_verified`, or `metadata_verified`.
   - `pdf_local` and `note_local` paths must be relative to `reference/` (e.g., `files/...`, `notes/...`) and exist on disk if non-null.
