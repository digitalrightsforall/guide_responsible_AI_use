# 人机分寸指北 · A Field Guide to Safe and Responsible AI Use

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![Pages](https://img.shields.io/badge/Compiled%20Pages-150%20Pages-174e42.svg)](https://rai.putongren.org/) [![Cited Sources](https://img.shields.io/badge/Verified%20Evidence-84%20Sources-8a2be2.svg)](https://rai.putongren.org/evidence/) [![Benchmarks](https://img.shields.io/badge/Benchmarks-13%20Studies-e76832.svg)](https://rai.putongren.org/benchmarks/) [![Community](https://img.shields.io/badge/Community-putongren.org-orange.svg)](https://putongren.org/)

> **How much should you tell AI, how much should you trust it, and how much should you let it act on your behalf?**
>
> **《人机分寸指北》 (A Field Guide to Safe and Responsible AI Use)** is a public-interest practical guide initiated by [**Digital Rights for All (普通人的数字权利 · putongren.org)**](https://putongren.org/). Built for everyday users, knowledge workers, students, writers, and developers, it translates empirical HCI research, safety benchmarks, and legal/regulatory norms into actionable checkpoints for daily AI conversations, long-document review, and autonomous AI Agents.

**English** | [中文版](README_CN.md) | 📖 [Live Site (`rai.putongren.org`)](https://rai.putongren.org/) | 📚 [Evidence Library](https://rai.putongren.org/evidence/) | 📊 [Benchmark Explorer](https://rai.putongren.org/benchmarks/)

---

## 🌟 Core Structure & Three Reading Paths

Focused on real decisions at the prompt box and terminal, the guide organizes safe and responsible AI practice across **three progressive themes**, **18 risk units**, **6 everyday scenarios**, **13 interactive benchmark studies**, and **84 source citations**:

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
│   ├── src/                        # Python site generator & verification gate
│   │   ├── build.py                # Builds static assets & compiles HTML pages into site/
│   │   ├── verify.py               # Verifies page routing, citations, benchmarks & links
│   │   ├── stream_guides.py        # Three sequential narrative chapters
│   │   ├── knowledge.py            # Risk units, mechanisms, evidence & citation refs
│   │   ├── evidence_meta.py        # Full bibliographic metadata & AI-drafted concise reading briefs
│   │   ├── content.py              # Scenarios, unit summaries & tool checklists
│   │   ├── benchmarks.py           # Comparative benchmark study cards & bench-data.js
│   │   ├── routes.py               # Clean directory URLs, legacy redirects, robots & sitemap
│   │   └── layout.py / reading.py / practice.py / plates.py / brand.py / evidence_lib.py
│   ├── assets/                     # Hand-authored CSS, JS (app.js, bench.js) & SVG/WebP art
│   ├── data/default-watch.json     # Structured product default probes
│   └── URL对照表.csv               # Legacy filename to hierarchical URL mapping
├── site/                           # Gitignored compiled output (built in cloud by Vercel & GitHub Pages)
├── reference/                      # Upstream research & standards registry (academic papers, preprints, laws)
├── scripts/
│   ├── validate-references.js      # Bidirectional check across reference/ and guide/src/
│   └── serve.js                    # Local no-cache preview server
├── docs/
│   ├── guide-maintenance.md        # Active routing, editorial scope & maintenance manual
│   ├── eval/                       # Evaluation probe notes
│   └── archive/                    # Read-only historical specs & prototype notes
├── .agents/skills/                 # Project skills (literature intake & humanizer)
├── AGENTS.md / DESIGN.md           # Agent guide & visual/UX design baseline
├── vercel.json                     # Vercel cloud build & output configuration (`npm run build && npm test` -> `site`)
└── package.json
```

> [!NOTE]
> **Looking for the earlier `SKILL.md` Catalog & Incidents Database (v2.5)?**
> The previous 44-skill `SKILL.md` library and 31-incident database are permanently archived on Git tag **`v2.5-legacy`** (branch `archive/v2.5-legacy`). Legacy root URLs (`library.html`, `incidents.html`, `default-check.html`, `default-watch.html`, `methodology.html`) automatically redirect to corresponding sections of the new guide.

---

## 🧪 Local Development & Quality Gates

Requires **Python 3.10+** and **Node.js 18+**:

```bash
# 1. Build the complete static site from guide/ into site/
npm run build

# 2. Run all verification gates (site integrity + bidirectional reference registry)
npm test

# 3. Preview locally (supports clean directory URLs on http://localhost:3000)
npm run serve
```

Individual gates:
- `npm run verify` → runs `python3 -B guide/src/verify.py`
- `npm run test:refs` → runs `node scripts/validate-references.js`

---

## 🤝 Contributing & License

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [`docs/guide-maintenance.md`](docs/guide-maintenance.md) before opening a Pull Request.

[MIT License](LICENSE) © 2026 Digital Rights for All (putongren.org) & Responsible AI Use Contributors
