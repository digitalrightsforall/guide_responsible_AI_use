# 负责任与安全使用 AI 文献库：Scope、双轴适用性标尺与数据规范（v2.0）

- **文档版本**：v2.0
- **更新日期**：2026-12-22
- **关联资产**：
  - 核心数据台账：[catalog.json](catalog.json)
  - 台账入口索引：[README.md](README.md)
  - 校验脚本：[validate-references.js](../scripts/validate-references.js)
  - 新版指南与站内 `/evidence/`：[guide/src/](../guide/src/) · [站点导航与内容维护](../docs/guide-maintenance.md)
  - 第一轮 Deep Research 候选池：[research/round1-candidates.md](research/round1-candidates.md)

---

## 1. 定位与站内生态分工（上下游双层边界）

本目录（`reference/`）是服务于新版指南《人机分寸指北》（[`guide/src/`](../guide/src/)）的**上游研究文献与规范档案库（Upstream Research & Standards Registry）**，与站点下游 `/evidence/`（`guide/src/knowledge.py` + `evidence_meta.py`）形成清晰分工：

| 层级与模块 | 核心职责 | 收录范围（上下游双层分工） | 准入与门禁 |
| :--- | :--- | :--- | :--- |
| **上游：`reference/`**（本库） | 研究资产沉淀、双轴适用性评估、原文 PDF 与精读笔记归档 | 仅收录 **4 类研究与规范文献**：`peer_reviewed`（同行评审）、`preprint`（预印本）、`think_tank`（智库报告）、`policy_standard`（官方规章/司法意见/国家技术指引）；含暂未引用的储备文献（`archived`）与已归档但超出新版选题边界的历史条目（`out_of_scope`） | `node scripts/validate-references.js` |
| **下游：`site/evidence/`（源码在 `guide/src/`）** | 读者即时查证、完整引文展示与站内正文回链 | 涵盖 **6 类实际被正文/测评引用的外部出处**：`peer`、`preprint`、`law`、`court`、`vendor`、`media`；**严格仅限正文已引用条目**（零悬空书目） | `python3 -B guide/src/verify.py` |
| **直入下游规则** | 避免学术台账膨胀 | 厂商帮助文档（`vendor`）、个案判决/监管通报（`court`）、新闻与实践文章（`media`）以及仅作事实核验例证的期刊撤稿通告（如 `bmj`、`frontiers`），**不入 `catalog.json`**，在写入正文时直接核验 URL 与日期后录入 `knowledge.py` 与 `evidence_meta.py` | 双向覆核：正文引用的非撤稿 `peer`/`preprint`/`law` 须 100% 在 `catalog.json` 登记 |

### 版式与结构参考（借鉴与改造）
本库延续高信息密度公共简报的循证结构设计：
1. **来源层级区分**：区分 `peer_reviewed`、`think_tank`、`preprint` 与 `policy_standard`。
2. **「中外双轴适用性」标尺**：拒绝单一扁平地域标签，强制把每篇研究拆分为「模型生态适用性（对中国大模型/客户端）」与「社会法律价值适用性（中国法制与文化语境）」两根独立坐标。
3. **正文整合追踪（`guide_integration`）**：每条 `REF-XXX` 显式追踪其是否进入新版指南正文（`cited` / `archived` / `out_of_scope`）及其对应的 `site_keys` 与 `guide_units`。

---

## 2. 收录边界（Scope：对照 2026-12-22 新版指南边界）

### 2.1 核心研究问题
> 当日常用户、知识工作者、开发者以及青少年/银发群体使用**通用大语言模型、能调用工具的智能体与连续运行的智能体系统**时，即使不存在恶意第三方，产品的能力局限、默认设置、对话设计与制度环境如何导致误用并影响人的**认知能动性、隐私边界、心理/物理安全与法律权益**？以及哪些技术、交互或制度干预经过检验**真正有效或无效**？

### 2.2 纳入范围（In-Scope）
1. **来源层级（`source_tier`）**：
   - `peer_reviewed`：**同行评审学术文献**（如 CHI, CSCW, FAccT, ICLR, ACL, IEEE S&P, USENIX Security, Science, Nature 系列及中文 CSSCI 法学、新闻传播、心理学、教育学核心期刊）。
   - `think_tank`：**独立智库、监管研究机构与公益技术评测报告**（如 Data & Society, Mozilla Foundation, Ada Lovelace Institute, NIST, UNESCO, 中国信通院 CAICT, 社科院, 南都数字经济治理研究中心等）。
   - `preprint`：**精选高影响预印本**（如 arXiv / SSRN 上方法论透明、实验设计严谨且对当前暗黑模式或认知机制有关键填补的前沿研究；前端必须注明“预印本 · 未经同行评审”）。
   - `policy_standard`：**法律法规、部门规章、最高司法文件与官方技术标准/指引**（如全国网安标委 TC260 指引、网信办部门规章、最高法指导意见等）。
2. **时间分层（`era`）**：
   - `recent`（2023 年至今大模型与 Agent 时代的一线实证与治理研究，构成文献库主体与时间趋势统计池）。
   - `foundational`（2023 年前的奠基性理论与人因锚点，如 Nissenbaum 场景完整性、Sweeney 准标识符、Buçinca 认知强制、Elish 道德缓冲器；严格控制在少而精，不混入近年发表量趋势统计）。
3. **透明性标记**：
   - `vendor_affiliated: boolean`：凡由商业 AI 厂商（如 OpenAI, Anthropic, Google, Meta, Microsoft, 字节, 阿里, 百度等）主导、资助或联合署名的研究/行业框架，**必须标为 `true`**。

### 2.3 明确排除与降级归档（Out-of-Scope）
对照 `docs/guide-maintenance.md`（2026-12-22 选题边界）：
- **指南正文排除**：第三方诈骗、恶意攻击演示、漏洞通告（CVE）、MCP 工具投毒攻击评测（如 `REF-030` MCPTox）以及通用网络安全防护，**不写入新版指南正文**（若此前已完成本地 PDF 精读归档，在 `catalog.json` 保留记录并标为 `"guide_integration": { "status": "out_of_scope" }`）；
- **全库排除**：纯模型底层能力跑分榜单（如 MMLU, GSM8K, SWE-bench 刷榜，除非专门测量暗黑模式、谄媚、操控或安全退化）；无实证或制度依据的纯宏观口号与厂商公关白皮书；纯军事 AI 或地缘算力竞赛；未经一手来源核验的文献。
- **走下游 `/evidence/` 而非本库**：厂商帮助文档、个案判决/通报、媒体新闻报道与单条期刊撤稿声明，在进入正文时直接核验后录入 `guide/src/`。

---

## 3. 七大核心主题分区（Themes）

每篇文献指定 **1 个主主题（`primary_theme`）** 与 **0–2 个次主题（`secondary_themes`）**：

| `id` | 中文名称 | 英文名称 | 核心覆盖议题 |
| :--- | :--- | :--- | :--- |
| `dark-patterns` | 暗黑模式与对话操控 | Dark Patterns & Persuasion | 谄媚迎合（Sycophancy）、隐蔽改写（Sneaking）、拟人留存、品牌/生态导流偏见、隐私套话、说服极化 |
| `cognitive-agency` | 认知依赖与能动性退化 | Cognitive Overreliance & Agency | 认知卸载 vs 认知投降、虚假自信膨胀、时间压力崩溃、技能萎缩（Deskilling）、长对话漂移 |
| `privacy-memory` | 隐私、记忆与数据流边界 | Privacy, Memory & Data Flows | 默认训练采集与退出摩擦、跨会话自动记忆侧写、去标识化失效与推理还原、场景完整性 |
| `agent-autonomy` | Agent 自主权与操作劫持 | Agent Autonomy & Hijacking | 人类控制层级（Operator→Observer）、网页暗黑模式对 Web Agent 劫持、间接提示词注入、MCP/Skill 供应链、代码助手安全缺陷 |
| `companionship-vulnerable` | 情感陪伴、健康与脆弱群体 | Companionship, Health & Vulnerable Groups | 通用模型滑向情感/治疗替代、危机转介失效、青少年（Youth）与老年人（Elderly）风险、深伪易感性 |
| `interventions-literacy` | 干预有效性与 AI 素养 | Interventions, Defaults & Literacy | 有效干预（Opt-out 默认、认知强制 CFF、实时操控标注、第三人称视角）vs 无效/反效果干预（泛化免责声明、监控式家长软件）、中外 AI 素养框架 |
| `liability-governance` | 责任归属、监管与平台规范 | Liability, Governance & Norms | 人类在环（HITL）局限与道德缓冲器、平台默认安全义务、生成内容标识、中美欧人工智能规制比较 |

---

## 4. 核心差异化：中外双轴适用性标尺（Dual-Axis Applicability）

为了杜绝“把英文样本结论不加区分地套用到中国产品与法律环境”或“盲目排斥普适人因机理”，每篇文献**必须**同时完成两根独立标尺的评级，并附一句简洁的双语依据（`rationale_zh` / `rationale_en`）。

### 轴 1：模型与产品生态适用性（`model_applicability`）
先如实记录研究对象的模型来源（`tested_models_origin`）：
- `overseas_only`：仅实测海外模型/产品（如 ChatGPT, Claude, Gemini, Llama, Replika 等）
- `cn_only`：仅实测中国模型/产品（如 DeepSeek, 通义千问 Qwen, 豆包, Kimi, 文心一言, 元宝等）
- `both_cn_overseas`：同时包含中外模型横向评测
- `model_agnostic`：理论框架、法律/素养规范或人因通用机制，不绑定特定商用模型

再评定结论向中国主流大模型与客户端的**迁移度（`cn_model_transferability`）**：
- `direct_cn_empirical`（**含中国直接实证**）：研究本身直接评测了 DeepSeek/Qwen/豆包/Kimi 等中国模型或本土 App。
- `high_mechanism_transfer`（**高机理迁移**）：虽只测海外模型或为通用实验，但其结论源于 RLHF 偏好对齐、上下文统计推理、网页 DOM 交互或人类认知偏误等共性机制，对中国模型高度成立（需标注尚缺本土量化跑分）。
- `conditional_transfer`（**条件迁移 / 需本土复测**）：结论受国产客户端默认开关路径、超级 App 生态导流、内置实名与强内容审校策略等产品设计影响较大，引用时必须提示“不可直接外推具体百分比”。
- `low_or_product_specific`（**绑定特定海外产品**）：高度依赖某个海外专属产品机制（如特定平台的家长控制界面、特定英语社区政策），仅作参照。

### 轴 2：社会、文化与法律价值适用性（`socio_legal_applicability`）
记录实证样本所在地域（`study_geography`），并评定**社会法理对齐度（`alignment`）**：
- `cross_cultural_human_factors`（**跨文化人因共性**）：反映普遍认知或发展心理学规律（如时间压力破坏批判性核验、低龄儿童难以分辨 AI 合成内容），中外普适。
- `cn_law_distinct_or_stricter`（**中国法制路径不同或更严**）：中国在《个人信息保护法》（单独同意与便捷撤回）、《生成式人工智能服务管理暂行办法》《互联网信息服务深度合成管理规定》《人工智能生成合成内容标识办法》以及声音权/假案号司法惩戒上形成了更具体或更严格的规范路径；欧美基于“第一修正案 / HIPAA / 行业自律”的分析不能直接照搬。
- `western_norm_caveat`（**隐含欧美社会价值前提**）：实验假设或政策建议建立在欧美特定社会背景上（如个人主义亲子边界、美国商业医保可及性导致的“AI 替代看病”、西方政治极化语境），在中国“家庭代际共管 / 公立医院可及性 / 企事业单位保密纪律”下需做语境校准。
- `cn_native_context`（**中国本土原生语境**）：直接扎根中国司法裁判、网信监管框架、本土企事业单位保密或中国家庭/消费生态的研究。

---

## 5. `reference/catalog.json` 数据结构规范

```json
{
  "version": "1.0.0",
  "updated_at": "YYYY-MM-DD",
  "themes": [
    { "id": "dark-patterns", "name_zh": "...", "name_en": "...", "desc_zh": "...", "desc_en": "..." }
  ],
  "studies": [
    {
      "id": "REF-001",
      "slug": "ye-ricks-2026-mapping-empirical-research-chatbot-design",
      "short_zh": "12–18字以内中文短名",
      "short_en": "Short Name (<=32 chars)",
      "title": "Exact primary-source title",
      "authors": "Author 1, Author 2",
      "published": "2026-12",
      "year": 2026,
      "era": "recent",
      "venue": "Data & Society (Landscape Analysis)",
      "source_tier": "think_tank",
      "vendor_affiliated": false,
      "doi": "10.69985/LUWG9810",
      "url": "https://doi.org/10.69985/LUWG9810",
      "pdf_local": "files/ye-ricks-2026-mapping-empirical-research-chatbot-design.pdf",
      "note_local": "notes/ye-ricks-2026-mapping-empirical-research-chatbot-design.md",
      "primary_theme": "companionship-vulnerable",
      "secondary_themes": ["dark-patterns", "interventions-literacy"],
      "finding_zh": "核心实证结论与关键数据（中文，不夸大、带样本/边界）",
      "finding_en": "Plain-language empirical finding with key numbers & caveats",
      "model_applicability": {
        "tested_models_origin": "overseas_only",
        "tested_models_list": ["ChatGPT", "Claude", "Gemini", "Replika", "Character.AI"],
        "cn_model_transferability": "high_mechanism_transfer",
        "rationale_zh": "...",
        "rationale_en": "..."
      },
      "socio_legal_applicability": {
        "study_geography": "US & High-Income Western",
        "alignment": "western_norm_caveat",
        "rationale_zh": "...",
        "rationale_en": "..."
      },
      "guide_integration": {
        "status": "cited",
        "site_keys": ["ye_ricks"],
        "guide_units": ["dark-patterns", "dependence", "influence", "memory", "retention", "wellbeing"],
        "note": "Optional rationale (recommended for archived/out_of_scope)"
      },
      "project_links": {
        "incidents": ["case-ai-sycophancy-raine-openai-2025"],
        "skills": ["devils-advocate-reviewer"],
        "default_scenarios": ["personal-advice-health"]
      },
      "verification": {
        "status": "primary_verified",
        "scope_read": "full_text",
        "verified_date": "2026-12-10"
      }
    }
  ],
  "links": [
    {
      "from": "REF-006",
      "to": "REF-012",
      "type": "builds",
      "note_zh": "...",
      "note_en": "..."
    }
  ],
  "threads": [
    {
      "id": "lesson-1",
      "title_zh": "...",
      "title_en": "...",
      "studies": ["REF-001", "REF-002"],
      "summary_zh": "...",
      "summary_en": "...",
      "takeaway_zh": "...",
      "takeaway_en": "...",
      "cn_context_note_zh": "...",
      "cn_context_note_en": "..."
    }
  ],
  "evidence_gaps": [
    {
      "id": "gap-1",
      "title_zh": "...",
      "title_en": "...",
      "detail_zh": "...",
      "detail_en": "..."
    }
  ]
}
```

### `guide_integration` 与历史 `project_links` 字段约定
- **`guide_integration`（必填）**：追踪每条研究文献向新版指南 `guide/src/` 的落地状态：
  - `status`：`cited`（已写入新版指南正文并上架 `/evidence/`）｜ `archived`（合格研究/标准储备，暂未写入正文）｜ `out_of_scope`（按 2026-12-22 选题边界排除出新版指南，保留本地档案）。
  - `site_keys`：`guide/src/knowledge.py` 中 `refs` 的对应短键数组；仅当 `status === "cited"` 时非空。
  - `guide_units`：`guide/src/content.py` 中实际引用该文献的专题 `slug` 数组；仅当 `status === "cited"` 时非空。
  - `note`（可选）：说明储备用途或排除理由。
- **`project_links`（可选兼容字段）**：保留对已归档的 v2.5 站点（tag `v2.5-legacy` 中的 `incidents` / `skills` / `default_scenarios`）的映射兼容性，新入库文献若无对应项可留空对象或空数组。

### 一手核验铁律
1. 每条 `REF-XXX` 必须能通过 `url` 或 `doi` 追溯到出版商、arXiv/SSRN、国家/国际标准机构或智库官网原件页，**严禁仅凭记忆填写页码、DOI 或会议状态**。
2. 若在 arXiv/SSRN 上尚未经同行评审，即便已有知名学者引用，也必须诚实标注 `"source_tier": "preprint"`；只有确认被正式期刊、会议录（如 CHI, ICLR, IEEE S&P, CSCW, CSSCI）收录后，才可标为 `"peer_reviewed"`。
3. 任何未在原件中实际出现的模型名字、统计数字或法律条款，一律不得写入 `finding_zh` 与 `rationale_zh`。
