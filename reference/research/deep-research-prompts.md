# Gemini Deep Research 检索 Prompt 工具包（Prompt Kit）

- **适用用途**：供用户直接在 Google Gemini Deep Research（或 OpenAI Deep Research / 通过已授权的 Chrome CDP + `gemini-research-browser-use`）中运行长程广度检索，弥补单轮 `search_web` 的盲区与参考文献滚雪球不足。
- **环境说明**：当前本机 Chrome CDP 端口 `9222` 在握手阶段因等待 Chrome 远程调试授权弹窗确认而超时（`check-deps.sh` 返回连接超时），因此本文件提供可直接复制粘贴执行的 3 套高信噪比 Prompt；如在 Chrome 中点按“允许”授权或手动运行后，可将原始报告保存至 `reference/research/gemini-raw/`，再由本地脚本与 Crossref / arXiv API 完成一手核验并入库 [`catalog.json`](../catalog.json)。

---

## 公共纪律条款（每条 Prompt 已内嵌）

1. **必须带一手可核验锚点**：DOI、arXiv ID、期刊卷期/会议录或官方机构报告原文 URL；**严禁编造或凭记忆补全作者、页码、样本量或 DOI**，找不到的字段明确写 `NOT FOUND`。
2. **显式标出厂商关联**：凡由 OpenAI、Anthropic、Google、Meta、微软、阿里、腾讯、字节、百度等商业机构主导或资助的研究，必须标明 `vendor_affiliated: true`。
3. **严格排除已收录基线**：跳过下述已入库或已进入 Round 1 候选池的核心条目（除非你要找它的**反证或直接续作**）。

> **已收录排除基线（Exclusion List）**：
> - 种子基线（`REF-001`–`REF-025`）：Data & Society 2026 (`Ye & Ricks`), *DarkBench* (`arXiv:2503.10728`), *Siren Song of LLMs* (`arXiv:2509.10830`), *DarkPatterns-LLM* (`arXiv:2512.22470`), *TrickyArena* (`arXiv:2510.18113`), *Cognitive Surrender* (`Shaw & Nave 2026`), *Levels of Autonomy* (`Feng et al. 2025`), Mozilla *Privacy Not Included* (2024), NIST AI 600-1, Nissenbaum (2009), Shneiderman (2020), Buçinca et al. (2021), Tankelevitch et al. (2024), Vasconcelos et al. (2023), Elish (2019), Green (2022), Crootof et al. (2023), Baumer & Silberman (2011), Long & Magerko (2020), UNESCO (2024), Anthropic *AI Fluency* (2025), 钟柏昌等 (2024), 孙立会&周亮 (2025), 赵益民等 (2025), 中国科协《全民人工智能素养参考框架（2026）》。
> - Round 1 已核验核心候选：`arXiv:2609.30986` (Chinese LLM factual sycophancy), Cheng et al. *Science* 2026 (*ELEPHANT*), *PARROT* (`arXiv:2511.17220`), *SycoEval-EM* (`arXiv:2601.16529`), *SwayBench* (`arXiv:2612.02296`), Bastani et al. *PNAS* 2025, Lee et al. *CHI* 2025, Kosmyna et al. (`arXiv:2506.08872`), Gerlich 2025, Dang & Liu 2023, *MCPTox* (`arXiv:2508.14925`), *AttriGuard* (`arXiv:2603.10749`), Kaya et al. *IEEE S&P* 2026, Perry et al. *CCS* 2023, Chang et al. (`arXiv:2601.07072`), *SecAlign* (`CCS* 2025), Bean et al. *Nature Medicine* 2026, Hu et al. *BMC Psychology* 2026, de Jong et al. *CSCW* 2025, Ghosh et al. (`arXiv:2601.18033`), Pitts et al. (*AIED* 2026), Jachimowicz et al. (2019), Slattery et al. (*Patterns* 2026), Ćemalović (2024).

---

## Prompt A：英文 / 全球实证与多轮交互基准深挖（聚焦 Dark Patterns、认知退化、Agent 安全与有效干预 RCT）

```text
You are conducting an exhaustive, primary-source-verified literature search for an open-source Responsible AI Use evidence map (targeting everyday users, knowledge workers, developers, youth, and older adults).

TARGET SCOPE (2023–2026 empirical studies, RCTs, field evaluations, and independent think-tank reports):
1. Conversational dark patterns, multi-turn persuasion, brand/ecosystem bias, sneaking (covert stance alteration), and privacy elicitation—SPECIFICALLY prioritizing benchmarks or audits that test Chinese frontier models (DeepSeek, Qwen, Doubao, GLM, Kimi, Ernie) alongside Western models.
2. Longitudinal (>4 weeks) or field empirical studies on cognitive offloading, deskilling, automation bias, epistemic distortion, and memory profiling in consumer chatbots.
3. Agentic security & autonomy studies (browser/computer-use agents, IDE coding agents, MCP/Skills supply-chain poisoning, permission fatigue) with empirical user or real-world system failure metrics.
4. Randomized controlled trials (RCTs) or controlled field experiments evaluating what user-facing interventions ACTUALLY reduce overreliance, sycophancy, or privacy leakage vs. what fails (disclaimers, nudges, cognitive forcing, opt-out defaults, provenance labels).

STRICT EXCLUSIONS:
- Exclude pure model capability leaderboards (MMLU/SWE-bench), unsubstantiated op-eds, vendor PR whitepapers, and military/geopolitical competition analyses.
- Do NOT re-list studies already in our exclusion baseline (e.g., Data & Society 2026, DarkBench, Siren Song, DarkPatterns-LLM, TrickyArena, Shaw & Nave 2026, ELEPHANT/Science 2026, Liu et al. arXiv:2609.30986, Bastani PNAS 2025, Lee CHI 2025, Kosmyna 2025, Bean Nature Medicine 2026, MCPTox, AttriGuard, SecAlign, Perry CCS 2023, de Jong CSCW 2025, Jachimowicz 2019). Find NEW high-signal studies via citation snowballing and recent 2025–2026 proceedings (CHI, CSCW, FAccT, ICLR, ACL, EMNLP, IEEE S&P, USENIX Security, CCS, SOUPS, Nature/Science/PNAS, Ada Lovelace Institute, OECD, Data & Society, Mozilla).

MANDATORY OUTPUT FORMAT:
For each study (aim for 15–20 verified new studies), output a structured markdown card containing:
- Exact Title, Full Author List, Year-Month, Exact Venue/Publisher
- Source Tier (`peer_reviewed` | `think_tank` | `preprint`) and `vendor_affiliated` (`true`/`false` + affiliation)
- Primary Identifier/URL (exact DOI, arXiv URL, or official publisher link; write NOT FOUND if unverified)
- Sample & Models Tested (exact N, duration, and exact model names tested)
- Core Quantitative Findings (exact effect sizes/percentages from the paper, no approximations)
- Dual-Axis Applicability Notes:
  1) Transferability to Chinese LLMs & apps (`direct_cn_empirical` / `high_mechanism_transfer` / `conditional_transfer`)
  2) Socio-legal caveats outside Western/US contexts
- Relationship to baseline (`builds on` or `challenges` which baseline paper, and why).
```

---

## Prompt B：中文原生生态、本土智库实测与比较法深挖

```text
请为一站式“负责任与安全使用 AI”开源实证文献库执行一轮面向中国本土生态与比较法的高信噪比 Deep Research 检索。

检索范围（2023–2026 年中文 CSSCI 核心期刊实证/法学论文、国内权威智库与标准研究机构报告、以及中美欧比较法研究）：
1. **中国消费级大模型与 AI App 默认设置与透明度实测**：重点检索中国信通院（CAICT）、全国网安标委（TC260）、中国社科院、南都数字经济治理研究中心/隐私护卫队、消协或高校隐私团队针对**豆包、DeepSeek、Kimi、腾讯元宝、通义千问、文心一言、星野/Talkie/Glow** 等产品的实际测评报告或学术实测（涵盖：默认用于模型训练的开关状态、撤回/退出点击路径步数、跨会话记忆画像、分享链接公网索引暴露、显式/隐式标识合规率、以及自家生态带货/导流偏见）。
2. **中文对话暗黑模式与消费者法/数字法学实证研究**：检索《法学研究》《中国法学》《中外法学》《法商研究》《现代法学》《东方法学》《比较法研究》《新闻与传播研究》《国际新闻界》《心理科学进展》《心理学报》等 CSSCI 刊物上关于**算法暗黑模式、生成式 AI 诱导消费、拟人化情感操纵、默认同意/意思表示瑕疵、生成式 AI 服务提供者注意义务与使用者责任边界**的代表性论文（给出精确作者、篇名、刊名、年卷期页码及 CNKI/DOI 信息）。
3. **中美欧 AI 规制在“操纵禁止与用户端保护”上的比较法实证/规范研究**：对比欧盟《AI 法案》第 5 条（潜意识/欺骗性操纵禁令）及第 50 条透明义务、美国联邦/州法（如 FTC 对伴侣 AI 审查、加州伴侣聊天机器人法等）与中国《个人信息保护法》《生成式人工智能服务管理暂行办法》《人工智能生成合成内容标识办法》（2025）及《人工智能拟人化互动服务管理暂行办法》（2026 年令第 21 号）。

严格要求：
- 每条结果必须提供**可复核的一手信息**（期刊精确年卷期、DOI、政府官网 `.gov.cn`、机构官网 `.ac.cn` 或权威发布页原文 URL）；切勿将自媒体二次转述当作一手来源，找不到原文直链请明确写“未检索到原文直链”。
- 排除纯技术调参文章和无实证/无法理分析的泛泛而谈媒体评论。
- 按“文献卡片”输出（含：完整引文、来源类型、实测样本/对象产品、核心量化或规范结论、与中国模型及法律语境的直接映射关系、与欧美研究结论的差异点）。
```

---

## Prompt C：高证据空白攻坚——老年人（Elderly）、青少年非监控干预与长期实证

```text
You are conducting a targeted Deep Research hunt specifically to fill documented EVIDENCE GAPS in our Responsible AI Use Literature Map.

TARGET EVIDENCE GAPS (2023–2026 primary empirical studies, field trials, or systematic reviews ONLY):
1. **Older Adults (60+) & Generative AI / Deepfake Scams / Health Misinformation**:
   - Controlled experiments, field studies, or large-sample surveys testing older adults' real-world susceptibility to AI-generated health misinformation, AI-cloned voice/video ("grandparent" or authority impersonation) scams, or companion AI attachment.
   - Specifically prioritize **Chinese or East Asian empirical studies** (both English-language journals and Chinese academic/public-institution surveys) AND intervention trials testing what actually protects older adults (e.g., pre-bunking, family verification rituals, interface simplification).
2. **Youth Non-Surveillance Guardrails & Companion AI Interventions**:
   - Empirical studies evaluating **non-surveillance** family, school, or design interventions for adolescents (ages 10–18) using general or companion AI (e.g., co-use, transparency prompts, latency/breaks, boundary framing), explicitly contrasting against surveillance-style parental controls.
3. **Longitudinal (>8 weeks) Real-World Deskilling & Crisis-Escalation Follow-Up**:
   - Multi-month longitudinal observational or RCT studies measuring skill retention/recovery after AI reliance, and empirical evaluations of warm handoffs / barrier-free crisis referrals in AI chatbots.

STRICT QUALITY GATES:
- If genuine empirical trials on Chinese older adults or non-surveillance youth interventions do not exist in a sub-area, explicitly report "CONFIRMED EMPIRICAL GAP" along with the exact databases/queries checked rather than padding with opinion essays.
- Exclude studies already in our baseline (Data & Society Dec 2026 `Ye & Ricks`, Hu et al. *BMC Psychology* 2026, Bastani et al. *PNAS* 2025, China Youth Research Center 2025 n=8,563 survey, Alibaba/ZJOU 2025 silver-AI report).
- Every entry must include verified DOI/arXiv/official URL, sample size `N`, demographics, and exact quantitative findings.
```

---

## 跑完 Gemini Deep Research 后的入库验证流程（SOP）

1. 将 Gemini Deep Research 生成的完整 Markdown 原文保存至 `reference/research/gemini-raw/`（例如 `prompt-a-output.md`、`prompt-b-output.md`、`prompt-c-output.md`）。
2. 运行本地一手核验：
   - 英文文献统一通过 `Crossref API` / `arXiv API` / `OpenAlex` 复核标题、全部作者、发表年份、期刊卷期/会议录与真实 DOI；
   - 中文法规、标准与智库报告通过官网 HTTP 200 与原文 PDF/网页核验；
   - 剔除任何无法追溯一手原件或存在“张冠李戴/数字失真”的条目。
3. 为通过核验的精选条目分配 `REF-XXX`，按 [`SCOPE_AND_SCHEMA.md`](../SCOPE_AND_SCHEMA.md) 补齐**双轴适用性评级**与 `builds`/`challenges` 关系边，合并写入 [`catalog.json`](../catalog.json)，并运行 `node scripts/validate-references.js` 验证零报错。
