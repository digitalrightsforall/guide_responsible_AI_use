# 人机分寸指北 · A Field Guide to Safe and Responsible AI Use

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![Pages](https://img.shields.io/badge/Compiled%20Pages-150%20Pages-174e42.svg)](https://rai.putongren.org/) [![Cited Sources](https://img.shields.io/badge/Verified%20Evidence-112%20Sources-8a2be2.svg)](https://rai.putongren.org/evidence/) [![Benchmarks](https://img.shields.io/badge/Benchmarks-13%20Studies-e76832.svg)](https://rai.putongren.org/benchmarks/) [![Community](https://img.shields.io/badge/Community-putongren.org-orange.svg)](https://putongren.org/)

> **How much should you tell AI, how much should you trust it, and how much should you let it act on your behalf?**
>
> **《人机分寸指北》 (A Field Guide to Safe and Responsible AI Use)** is a public-interest practical guide initiated by [**Digital Rights for All (普通人的数字权利 · putongren.org)**](https://putongren.org/). Built for everyday users, knowledge workers, students, writers, and developers, it translates empirical HCI research, safety benchmarks, and legal/regulatory norms into actionable checkpoints for daily AI conversations, long-document review, and autonomous AI Agents.

**English** | [中文版](README_CN.md) | 📖 [Live Site (`rai.putongren.org`)](https://rai.putongren.org/) | 📚 [Evidence Library](https://rai.putongren.org/evidence/) | 📊 [Benchmark Explorer](https://rai.putongren.org/benchmarks/)

---

## 🌟 Core Structure & Three Reading Paths

Focused on real decisions at the prompt box and terminal, the guide organizes safe and responsible AI practice across **three progressive themes**, **18 risk units**, **6 everyday scenarios**, **13 interactive benchmark studies**, and **112 source citations**:

1. **📖 Three-Chapter Sequential Reading (`/chapters/`)**
   - **Chapter 1 · Data & Privacy (`数据与隐私`)**: *How much should AI know?* Covers quasi-identifier re-identification (`identity`), non-upload redlines (`secrets`), chat deletion vs. backend retention (`retention`), cross-session profiling (`memory`), and local vs. cloud boundaries (`local-cloud`).
   - **Chapter 2 · Interaction & Influence (`互动与影响`)**: *How much should you trust AI?* Covers hallucinated citations (`sources`), sycophancy & persuasion (`influence`), conversational dark patterns (`dark-patterns`), health/crisis boundaries (`wellbeing`), cognitive surrender & learning (`dependence`), biased evaluation (`fairness`), long-context omissions (`long-context`), and publication liability (`rights`).
   - **Chapter 3 · Delegation & Control (`委托与控制`)**: *How much should AI do?* Covers broad cloud-drive permissions (`permissions`), multi-agent handoff drift (`workflow`), autonomous execution risks (`execution`), web dark-pattern checkout (`checkout`), and meaningful human oversight (`oversight`).

2. **🧭 By Everyday Scenario (`/scenarios/`)**
   - Two-click action guidance across 6 real-world tasks—no personal data upload required:
     - Uploading files or photos (`upload`)
     - Verifying an AI claim or long-document summary (`verify`)
     - Emotional support, health questions, or study help (`support`)
     - Drafting and publishing content (`publish`)
     - Connecting email, cloud drive, or codebases (`connect`)
     - Letting an AI Agent compare, fill forms, or place orders (`shop`)

3. **🔍 By Risk Atlas, Tool Checklists & Evidence (`/risks/`, `/tools/`, `/benchmarks/`, `/evidence/`)**
   - **Risk Triage (`/explore/` & `/risks/`)**: Symptom-first triage linking to plain-language risk briefs separating severity, personal controllability, empirically supported interventions, community practices, and platform/legal duties.
   - **Tool Type Checklists (`/tools/`)**: Inspect default settings for conversational assistants, search/writing tools, email/drive connectors, and browser/coding agents.
   - **Interactive Benchmark Comparisons (`/benchmarks/`)**: Side-by-side comparison across empirical studies (e.g., DarkBench, ELEPHANT, PARROT, SwayBench, SycoEval-EM, FIDA-Bench) with explicit metric definitions, tested model versions, and scope caveats.
   - **Evidence Library (`/evidence/`)**: Filterable index across peer-reviewed papers, preprints, laws/standards, court rulings, vendor docs, and media reports, backed by an upstream audited literature registry in [`reference/`](reference/README.md) with dual-axis CN/global applicability ratings.

---

## 🗂️ Repository Structure

```text
.
├── guide/                          # Canonical source of 《人机分寸指北》
│   ├── content/                    # Single-source YAML & Markdown (book, tokens, chapters, risks, scenarios, tools, benchmarks, evidence, pages, updates.yaml)
│   ├── templates/                  # Jinja2 page templates & reusable component macros
│   ├── src/                        # Python SSG engine (loader, registry, relations, citations, theme, renderer, search, routes, build, verify)
│   ├── assets/                     # 4-layer CSS (css/), JS (app.js, bench.js) & SVG illustrations (art/)
│   ├── data/default-watch.json     # Structured product default probes
│   └── migrations/                 # Frozen P0–P6 legacy routes (190 301s), metric IDs & baseline snapshots
├── site/                           # Gitignored compiled output (deployed exclusively via Vercel)
├── .build/                         # Gitignored build manifest (site-manifest.json)
├── reference/                      # Upstream research & standards registry (119 studies: papers, preprints, laws)
├── scripts/
│   ├── run-py.js                   # Isolated Python .venv bootstrapper (PyYAML / Jinja2 / Markdown)
│   ├── validate-references.js      # Bidirectional check across reference/ and manifest citations
│   ├── updates.py                  # Updates log README sync & `--since <git-ref>` diff summary
│   ├── baseline.py & test-*.py     # Baseline diff verifier & P1–P7 regression/extensibility suites
│   └── serve.js                    # Local no-cache preview server (supports 301 redirects)
├── docs/
│   ├── risk-meta-framework.md      # Risk meta-framework v1.0
│   ├── guide-maintenance.md        # Active routing, editorial scope & maintenance manual
│   ├── architecture-refactor-plan.md # Completed P0–P7 refactor architecture plan
│   ├── eval/                       # Evaluation probe notes
│   └── archive/                    # Read-only historical specs & prototype notes
├── .agents/skills/                 # Project skills (literature intake & humanizer)
├── AGENTS.md / DESIGN.md           # Agent guide & visual/UX design baseline
├── vercel.json                     # Vercel cloud build (`npm run setup:py && npm run build && npm test`) & 190 301 redirects
└── package.json
```

> [!NOTE]
> **Looking for the earlier `SKILL.md` Catalog & Incidents Database (v2.5)?**
> The previous 44-skill `SKILL.md` library and 31-incident database are permanently archived on Git tag **`v2.5-legacy`** (branch `archive/v2.5-legacy`). Legacy root URLs (`library.html`, `incidents.html`, `default-check.html`, `default-watch.html`, `methodology.html`) automatically redirect to corresponding sections of the new guide.

---

## 🧪 Local Development & Quality Gates

Requires **Python 3.10+** and **Node.js 18+**:

```bash
# 0. Initialize isolated Python environment (.venv with pinned requirements.txt)
npm run setup:py

# 1. Build the complete static site from guide/ into site/
npm run build

# 2. Run all verification gates (site integrity, references, P1–P7 suites & README updates sync)
npm test

# 3. Preview locally (clean directory URLs + 301 redirects on http://localhost:3000)
npm run serve
```

Individual gates & utilities:
- `npm run verify` → runs `node scripts/run-py.js guide/src/verify.py`
- `npm run test:refs` → runs `node scripts/validate-references.js`
- `npm run updates:sync` → syncs `guide/content/updates.yaml` into `README.md` / `README_CN.md`
- `npm run updates:since -- <git-ref>` → summarizes risk/source diffs since `<git-ref>`

---

## 🕒 Recent Updates

<!-- UPDATES:START -->
| Date | Type | Summary |
| :--- | :--- | :--- |
| `2026-12-24` | Structure | Completed P0–P7 architecture refactor—migrated content to YAML/Markdown (`guide/content/`), separated Jinja2 templates and 5-layer CSS (`tokens.json`), and moved to Vercel clean URLs with 190 server-side 301 redirects. |
| `2026-12-23` | New evidence | Ingested batch-1 literature and archived 56 PDFs—expanded upstream `reference/` registry to 119 studies and reader-facing `/evidence/` library to 112 cited sources across 18 risk units. |
| `2026-12-23` | Structure | Published risk meta-framework v1.0 (`docs/risk-meta-framework.md`) and documented the 3-layer MIT AI Risk Repository scope boundary on `/about/#scope-boundary`. |
| `2026-12-23` | Release | Promoted 《人机分寸指北》 to the main site (`rai.putongren.org`) and permanently archived the legacy v2.5 skill library and incident database under Git tag `v2.5-legacy`. |
| `2026-10-28` | Design | Completed accessibility polish, evidence library filtering, and cross-link audit across all three reading paths. |

See the full changelog on [`rai.putongren.org/about/#updates`](https://rai.putongren.org/about/#updates) (source: [`guide/content/updates.yaml`](guide/content/updates.yaml)).
<!-- UPDATES:END -->

---

## 🤝 Contributing & License

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [`docs/guide-maintenance.md`](docs/guide-maintenance.md) before opening a Pull Request.

[MIT License](LICENSE) © 2026 Digital Rights for All (putongren.org) & Responsible AI Use Contributors
