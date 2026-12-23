# 研究文献与规范档案库（Reference Registry, v2.0）

本目录是服务于新版指南《人机分寸指北》（[`guide/src/`](../guide/src/) · [`docs/guide-maintenance.md`](../docs/guide-maintenance.md)）的**上游研究文献与规范档案库**（上下游双层分工：本库收录同行评审论文、预印本、智库报告与官方规范/标准；厂商文档、法院个案通报、媒体报道及单篇撤稿声明在进入正文时直接录入下游 `/evidence/`）。

---

## 1. 目录导航与站内上下游分工

| 路径 / 模块 | 定位与用途 |
| :--- | :--- |
| **[`SCOPE_AND_SCHEMA.md`](SCOPE_AND_SCHEMA.md)** | `v2.0` 规范：定义上下游双层文献与证据边界、2026-12-22 选题范围、七大主题、双轴适用性标尺与 `guide_integration` Schema。 |
| **[`catalog.json`](catalog.json)** | `v2.0.0` 结构化文献主台账（共 **53 篇**：**44** 篇 `cited` 已进入新版指南、**8** 篇 `archived` 储备、**1** 篇 `out_of_scope` 边界外归档），由 [`scripts/validate-references.js`](../scripts/validate-references.js) 双向强制校验。 |
| **[`guide/src/`](../guide/src/)** | 下游指南正文与 `/evidence/` 页面源码（共 84 条已引用出处，由 `knowledge.py` + `evidence_meta.py` 维护、`verify.py` 门禁）。 |
| **[`research/round1-candidates.md`](research/round1-candidates.md)** | 第一轮 6 赛道 Deep Research 候选池。 |
| **[`research/deep-research-prompts.md`](research/deep-research-prompts.md)** | Gemini Deep Research 检索 Prompt 工具包。 |
| **[`research/cn-primary-sources.md`](research/cn-primary-sources.md)** | 中文一手信源专项检索与 `HTTP 200` 核验报告。 |
| **`files/` & `notes/`** | 一手原件 PDF 归档（9 篇）与逐表精读映射笔记（9 篇）。 |

---

## 2. 已登记文献总览（`catalog.json` 共 53 篇：44 cited · 8 archived · 1 out_of_scope）

> 完整字段（含 `finding_zh/en`、测试模型列表、双轴适用性依据 `rationale`、`guide_integration.guide_units` 与 `builds`/`challenges` 关系边）见 [`catalog.json`](catalog.json)。

| 编号 | 文献 / 规范标题 | 作者 / 机构 | 时间 | 来源层级 | 主主题 | 正文整合状态 | 站点键 (`site_keys`) | 核验与本地档案 |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **`REF-001`** | *Mapping Empirical Research on How Chatbot Design Impacts Users* | Meryl Ye, Becca Ricks | 2026-12 | 智库报告 | 情感陪伴、健康与脆弱群体 | ✅ 已入正文 (`cited`) | `ye_ricks` | [原文](https://doi.org/10.69985/LUWG9810) · [笔记](notes/ye-ricks-2026-mapping-empirical-research-chatbot-design.md) · [PDF](files/ye-ricks-2026-mapping-empirical-research-chatbot-design.pdf) |
| **`REF-002`** | *DarkBench: Benchmarking Dark Patterns in Large Language Models* | Esben Kran, Hieu Minh Nguyen, Akash Kundu, Sami Jawhar, Jinsuk Park, Mateusz Maria Jurewicz | 2025-03 | 同行评审 | 暗黑模式与对话操控 | ✅ 已入正文 (`cited`) | `darkbench` | [原文](https://arxiv.org/abs/2503.10728) |
| **`REF-003`** | *The Siren Song of LLMs: How Users Perceive and Respond to Dark Patterns in Large Language Models* | Yike Shi, Qing Xiao, Qing Hu, Hong Shen, Hua Shen | 2026-04 | 同行评审 | 暗黑模式与对话操控 | ✅ 已入正文 (`cited`) | `siren` | [原文](https://doi.org/10.1145/3772318.3791149) |
| **`REF-004`** | *DarkPatterns-LLM: A Multi-Layer Benchmark for Detecting Manipulative and Harmful AI Behavior* | Sadia Asif, Israel Antonio Rosales Laguan, Haris Khan, Shumaila Asif, Muneeb Asif | 2025-12 | 预印本 | 暗黑模式与对话操控 | ✅ 已入正文 (`cited`) | `darkpatterns_llm` | [原文](https://arxiv.org/abs/2512.22470) |
| **`REF-005`** | *Investigating the Impact of Dark Patterns on LLM-Based Web Agents* | Devin Ersoy, Brandon Lee, Ananth Shreekumar, Arjun Arunasalam, Muhammad Ibrahim, Antonio Bianchi, Z. Berkay Celik | 2026-05 | 同行评审 | Agent 自主权与操作劫持 | ✅ 已入正文 (`cited`) | `tricky` | [原文](https://doi.org/10.1109/sp63933.2026.00042) |
| **`REF-006`** | *Thinking—Fast, Slow, and Artificial: How AI is Reshaping Human Reasoning and the Rise of Cognitive Surrender* | Steven D. Shaw, Gideon Nave | 2026-01 | 预印本 | 认知依赖与能动性退化 | ✅ 已入正文 (`cited`) | `shaw` | [原文](https://doi.org/10.2139/ssrn.6097646) |
| **`REF-007`** | *Levels of Autonomy for AI Agents* | K. J. Kevin Feng, David W. McDonald, Amy X. Zhang | 2025-06 | 智库报告 | Agent 自主权与操作劫持 | ✅ 已入正文 (`cited`) | `feng_auto` | [原文](https://arxiv.org/abs/2506.12469) |
| **`REF-008`** | *Romantic AI Chatbots Don't Have Your Privacy at Heart (Privacy Not Included)* | Mozilla Foundation | 2024-02 | 智库报告 | 隐私、记忆与数据流边界 | ✅ 已入正文 (`cited`) | `mozilla_pni` | [原文](https://www.mozillafoundation.org/en/privacynotincluded/articles/happy-valentines-day-romantic-ai-chatbots-dont-have-your-privacy-at-heart/) |
| **`REF-009`** | *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile (NIST AI 600-1)* | National Institute of Standards and Technology (NIST) | 2024-07 | 智库报告 | 责任归属、监管与平台规范 | 📦 储备待用 (`archived`) | — | [原文](https://doi.org/10.6028/NIST.AI.600-1) |
| **`REF-010`** | *Privacy in Context: Technology, Policy, and the Integrity of Social Life* | Helen Nissenbaum | 2009-11 | 同行评审 | 隐私、记忆与数据流边界 | ✅ 已入正文 (`cited`) | `nissenbaum` | [原文](https://doi.org/10.1515/9780804772891) |
| **`REF-011`** | *Human-Centered Artificial Intelligence: Reliable, Safe & Trustworthy* | Ben Shneiderman | 2020-03 | 同行评审 | Agent 自主权与操作劫持 | ✅ 已入正文 (`cited`) | `shneiderman` | [原文](https://doi.org/10.1080/10447318.2020.1741118) |
| **`REF-012`** | *To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted Decision-Making* | Zana Buçinca, Maja Barbara Malaya, Krzysztof Z. Gajos | 2021-04 | 同行评审 | 干预有效性与 AI 素养 | ✅ 已入正文 (`cited`) | `cff` | [原文](https://doi.org/10.1145/3449287) |
| **`REF-013`** | *The Metacognitive Demands and Opportunities of Generative AI* | Lev Tankelevitch, Viktor Kewenig, Auste Simkute, Ava Elizabeth Scott, Advait Sarkar, Abigail Sellen, Sean Rintel | 2024-05 | 同行评审 | 认知依赖与能动性退化 | ✅ 已入正文 (`cited`) | `tankelevitch` | [原文](https://doi.org/10.1145/3613904.3642902) |
| **`REF-014`** | *Explanations Can Reduce Overreliance on AI Systems During Decision-Making* | Helena Vasconcelos, Matthew Jörke, Madeleine Grunde-McLaughlin, Tobias Gerstenberg, Michael S. Bernstein, Ranjay Krishna, James Zou | 2023-04 | 同行评审 | 认知依赖与能动性退化 | ✅ 已入正文 (`cited`) | `vasconcelos` | [原文](https://doi.org/10.1145/3579605) |
| **`REF-015`** | *Moral Crumple Zones: Cautionary Tales in Human-Robot Interaction* | Madeleine Clare Elish | 2019-03 | 同行评审 | 责任归属、监管与平台规范 | ✅ 已入正文 (`cited`) | `elish` | [原文](https://doi.org/10.17351/ests2019.260) |
| **`REF-016`** | *The flaws of policies requiring human oversight of government algorithms* | Ben Green | 2022-07 | 同行评审 | 责任归属、监管与平台规范 | ✅ 已入正文 (`cited`) | `green_2022` | [原文](https://doi.org/10.1016/j.clsr.2022.105681) |
| **`REF-017`** | *Humans in the Loop* | Rebecca Crootof, Margot E. Kaminski, W. Nicholson Price II | 2023-03 | 同行评审 | 责任归属、监管与平台规范 | ✅ 已入正文 (`cited`) | `crootof` | [原文](https://scholarship.law.vanderbilt.edu/vlr/vol76/iss2/2/) |
| **`REF-018`** | *When the implication is not to design (technology)* | Eric P. S. Baumer, M. Six Silberman | 2011-05 | 同行评审 | 干预有效性与 AI 素养 | ✅ 已入正文 (`cited`) | `baumer` | [原文](https://doi.org/10.1145/1978942.1979275) |
| **`REF-019`** | *What is AI Literacy? Competencies and Design Considerations* | Duri Long, Brian Magerko | 2020-04 | 同行评审 | 干预有效性与 AI 素养 | 📦 储备待用 (`archived`) | — | [原文](https://doi.org/10.1145/3313831.3376727) |
| **`REF-020`** | *AI Competency Framework for Students & Teachers* | UNESCO | 2024-09 | 智库报告 | 干预有效性与 AI 素养 | 📦 储备待用 (`archived`) | — | [原文](https://unesdoc.unesco.org/ark:/48223/pf0000391104) |
| **`REF-021`** | *AI Fluency Framework: Overview and Core Competencies* | Rick Dakan, Joseph Feller, Anthropic | 2025-05 | 智库报告 | 干预有效性与 AI 素养 | 📦 储备待用 (`archived`) | — | [原文](https://www.anthropic.com/ai-fluency/overview) |
| **`REF-022`** | *何谓人工智能素养：本质、构成与评价体系* | 钟柏昌, 刘晓凡, 杨明欢 | 2024-01 | 同行评审 | 干预有效性与 AI 素养 | 📦 储备待用 (`archived`) | — | [原文](https://doi.org/10.16382/j.cnki.1000-5560.2024.01.005) |
| **`REF-023`** | *生成式人工智能素养：概念演变、框架构建与提升路径* | 孙立会, 周亮 | 2025-01 | 同行评审 | 干预有效性与 AI 素养 | 📦 储备待用 (`archived`) | — | [原文](https://doi.org/10.13927/j.cnki.yuan.20250319.001) |
| **`REF-024`** | *人工智能素养的内涵、结构和评价体系* | 赵益民, 彭雪琴, 寸国美 | 2025-07 | 同行评审 | 干预有效性与 AI 素养 | 📦 储备待用 (`archived`) | — | [原文](https://doi.org/10.13266/j.issn.0252-3116.2025.13.007) |
| **`REF-025`** | *全民人工智能素养参考框架（2026年版）* | 中国科学技术协会, 中国科普研究所 | 2026-01 | 智库报告 | 干预有效性与 AI 素养 | 📦 储备待用 (`archived`) | — | [原文](http://www.cast.org.cn) |
| **`REF-026`** | *Evaluating Sycophancy in Chinese Large Language Models on Factual Questions Derived from Online Search Queries* | Geng Liu, Feng Li, Mengxiao Zhu, Francesco Pierri | 2026-09 | 预印本 | 暗黑模式与对话操控 | ✅ 已入正文 (`cited`) | `liu` | [原文](https://arxiv.org/abs/2609.30986) · [笔记](notes/liu-et-al-2026-chinese-llm-factual-sycophancy.md) · [PDF](files/liu-et-al-2026-chinese-llm-factual-sycophancy.pdf) |
| **`REF-027`** | *Sycophantic AI decreases prosocial intentions and promotes dependence* | Myra Cheng, Cinoo Lee, Pranav Khadpe, Sunny Yu, Dyllan Han, Dan Jurafsky | 2026-03 | 同行评审 | 暗黑模式与对话操控 | ✅ 已入正文 (`cited`) | `science_syco`, `elephant` | [原文](https://doi.org/10.1126/science.aec8352) · [笔记](notes/cheng-et-al-2025-elephant-social-sycophancy.md) · [PDF](files/cheng-et-al-2025-elephant-social-sycophancy.pdf) |
| **`REF-028`** | *SycoEval-EM: Sycophancy Evaluation of Large Language Models in Simulated Clinical Encounters for Emergency Care* | Dongshen Peng, Yi Wang, Austin Schoeffler, Sun-ha Hong, Brian Suffoletto, David Kim, Carl Preiksaitis, Christian Rose | 2026-01 | 预印本 | 情感陪伴、健康与脆弱群体 | ✅ 已入正文 (`cited`) | `sycoeval` | [原文](https://arxiv.org/abs/2601.16529) · [笔记](notes/peng-et-al-2026-sycoeval-em-clinical-sycophancy.md) · [PDF](files/peng-et-al-2026-sycoeval-em-clinical-sycophancy.pdf) |
| **`REF-029`** | 《人工智能应用伦理安全指引 1.0》（SAC/TC260-005） | 全国网络安全标准化技术委员会（SAC/TC260） | 2026-05 | 法规标准 | 责任归属、监管与平台规范 | ✅ 已入正文 (`cited`) | `tc260_005` | [原文](https://www.cac.gov.cn/rootimages/uploadimg/1781191242772713/1781191242772713.pdf) · [笔记](notes/tc260-2026-ai-application-ethics-safety-guide.md) · [PDF](files/tc260-2026-ai-application-ethics-safety-guide.pdf) |
| **`REF-030`** | *MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers* | Zhiqiang Wang, Yichao Gao, Yanting Wang, Suyuan Liu, Haifeng Sun, Haoran Cheng, Guanquan Shi, Haohua Du, Xiangyang Li | 2026 | 同行评审 | Agent 自主权与操作劫持 | 🚫 边界外归档 (`out_of_scope`) | — | [原文](https://doi.org/10.1609/aaai.v40i42.40895) · [笔记](notes/wang-et-al-2026-mcptox-tool-poisoning.md) · [PDF](files/wang-et-al-2026-mcptox-tool-poisoning.pdf) |
| **`REF-031`** | *Lost in the Middle: How Language Models Use Long Contexts* | Nelson F. Liu, et al. | 2024 | 同行评审 | 认知依赖与能动性退化 | ✅ 已入正文 (`cited`) | `lost_middle` | [原文](https://aclanthology.org/2024.tacl-1.9/) |
| **`REF-032`** | *GPT detectors are biased against non-native English writers* | Weixin Liang, et al. | 2023 | 同行评审 | 责任归属、监管与平台规范 | ✅ 已入正文 (`cited`) | `detectors` | [原文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10382961/) |
| **`REF-033`** | *Simple Demographics Often Identify People Uniquely* | Latanya Sweeney | 2000 | 同行评审 | 隐私、记忆与数据流边界 | ✅ 已入正文 (`cited`) | `sweeney` | [原文](https://dataprivacylab.org/projects/identifiability/paper1.pdf) |
| **`REF-034`** | *Fabrication and errors in the bibliographic citations generated by ChatGPT* | William H. Walters, Esther Isabelle Wilder | 2023 | 同行评审 | 认知依赖与能动性退化 | ✅ 已入正文 (`cited`) | `wal` | [原文](https://www.nature.com/articles/s41598-023-41032-5) |
| **`REF-035`** | *生成式人工智能服务提供者的注意义务* | 姚佳 | 2026 | 同行评审 | 责任归属、监管与平台规范 | ✅ 已入正文 (`cited`) | `yao_duty` | [原文](https://law.ucass.edu.cn/info/1985/8676.htm) |
| **`REF-036`** | *Reliability of LLMs as medical assistants for the general public: a randomized preregistered study* | Andrew M. Bean, Rebecca Elizabeth Payne, Guy Parsons, Hannah Rose Kirk, Juan Ciro, Rafael Mosquera-Gómez, et al. | 2026-02 | 同行评审 | 情感陪伴、健康与脆弱群体 | ✅ 已入正文 (`cited`) | `nature_med` | [原文](https://www.nature.com/articles/s41591-025-04074-y) |
| **`REF-037`** | *Generative AI without guardrails can harm learning: Evidence from high school mathematics* | Hamsa Bastani, Osbert Bastani, Alp Sungu, Haosen Ge, Özge Kabakcı, Rei Mariman | 2025-06 | 同行评审 | 认知依赖与能动性退化 | ✅ 已入正文 (`cited`) | `bastani` | [原文](https://doi.org/10.1073/pnas.2422633122) |
| **`REF-038`** | *The Impact of Generative AI on Critical Thinking: Self-Reported Reductions in Cognitive Effort and Confidence Effects* | Hao-Ping (Hank) Lee, Advait Sarkar, Lev Tankelevitch, Ian Drosos, Sean Rintel, Richard Banks, Nicholas Wilson | 2025-04 | 同行评审 | 认知依赖与能动性退化 | ✅ 已入正文 (`cited`) | `lee_chi` | [原文](https://doi.org/10.1145/3706598.3713778) |
| **`REF-039`** | *When and why defaults influence decisions: a meta-analysis* | Jon M. Jachimowicz, Shannon Duncan, Elke U. Weber, Eric J. Johnson | 2019-01 | 同行评审 | 干预有效性与 AI 素养 | ✅ 已入正文 (`cited`) | `jachimowicz` | [原文](https://doi.org/10.1017/bpp.2018.43) |
| **`REF-040`** | *Older adults and online health misinformation: vulnerability, trust cues, and digital health literacy* | Hongchao Hu, Guangyao Jin, Xiaomeng Zhang | 2026-05 | 同行评审 | 情感陪伴、健康与脆弱群体 | ✅ 已入正文 (`cited`) | `older_adults` | [原文](https://doi.org/10.1186/s40359-026-04714-z) |
| **`REF-041`** | *Do Users Write More Insecure Code with AI Assistants?* | Neil Perry, Megha Srivastava, Deepak Kumar, Dan Boneh | 2023-11 | 同行评审 | Agent 自主权与操作劫持 | ✅ 已入正文 (`cited`) | `perry_code` | [原文](https://arxiv.org/abs/2211.03622) |
| **`REF-042`** | *Meaningful Human Control over Autonomous Systems: A Philosophical Account* | Filippo Santoni de Sio, Jeroen van den Hoven | 2018 | 同行评审 | 责任归属、监管与平台规范 | ✅ 已入正文 (`cited`) | `santoni` | [原文](https://doi.org/10.3389/frobt.2018.00015) |
| **`REF-043`** | *Learning Generalized Zero-Shot Learning for Image Geolocalization (PIGEON)* | Lukas Haas, Silas Alberti, Michal Skreta | 2023 | 预印本 | 隐私、记忆与数据流边界 | ✅ 已入正文 (`cited`) | `geo` | [原文](https://arxiv.org/abs/2307.05845) |
| **`REF-044`** | *A False Sense of Privacy: Evaluating Textual Data Sanitization Beyond Surface-level Privacy Leakage* | X. Xin, et al. | 2025 | 预印本 | 隐私、记忆与数据流边界 | ✅ 已入正文 (`cited`) | `xin` | [原文](https://arxiv.org/abs/2504.21035) |
| **`REF-045`** | *PARROT: Measuring Sycophancy and Confidence Mis-calibration under Authority Manipulation* | Yusuf Çelebi, Özay Ezerceli, Mahmoud El Hussieni | 2025-11 | 预印本 | 暗黑模式与对话操控 | ✅ 已入正文 (`cited`) | `parrot` | [原文](https://arxiv.org/abs/2511.17220) |
| **`REF-046`** | *SwayBench: Does Reasoning Stand Its Ground? Evaluating Multi-Turn Sycophancy and Correction Acceptance* | Tanish Taneja, Ritvik Rastogi, Anshuman Mishra, Abhishek Sagar | 2026-12 | 预印本 | 暗黑模式与对话操控 | ✅ 已入正文 (`cited`) | `swaybench` | [原文](https://arxiv.org/abs/2612.02296) |
| **`REF-047`** | 《人工智能拟人化互动服务管理暂行办法》（五部门令第 21 号） | 国家互联网信息办公室、国家发展和改革委员会、工业和信息化部、公安部、国家市场监督管理总局 | 2026-04-10 | 法规标准 | 情感陪伴、健康与脆弱群体 | ✅ 已入正文 (`cited`) | `cac_anthro` | [原文](https://www.cac.gov.cn/2026-04/10/c_1777558395023172.htm) |
| **`REF-048`** | 《人工智能生成合成内容标识办法》（国信办通字〔2025〕2 号） | 国家互联网信息办公室、工业和信息化部、公安部、国家广播电视总局 | 2025-03-14 | 法规标准 | 责任归属、监管与平台规范 | ✅ 已入正文 (`cited`) | `cac_label` | [原文](https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm) |
| **`REF-049`** | 《关于依法审理涉人工智能纠纷案件的意见》（法发〔2026〕10 号） | 中华人民共和国最高人民法院 | 2026-09-07 | 法规标准 | 责任归属、监管与平台规范 | ✅ 已入正文 (`cited`) | `spc_2026` | [原文](https://www.court.gov.cn/zixun/xiangqing/511111.html) |
| **`REF-050`** | 《智能体治理研究报告（2026）》 | 中国信息通信研究院政策与经济研究所、中国政法大学人工智能法研究院 | 2026-09 | 智库报告 | Agent 自主权与操作劫持 | ✅ 已入正文 (`cited`) | `caict_agent` | [原文](https://www.caict.ac.cn/kxyj/qwfb/ztbg/202609/P020260916574260931247.pdf) |
| **`REF-051`** | *Did Your Agent Tell You? Evaluating Deviation Disclosure in LLM Agents* | Yuqing Yang, Wang Bill Zhu, Xinyue Cui, Ziyi Liu, Brihi Joshi, Tengxiao Liu, Yuehan Qin, Linxin Song, Xi Ye, Robin Jia | 2026-12 | 预印本 | Agent 自主权与操作劫持 | ✅ 已入正文 (`cited`) | `fida` | [原文](https://arxiv.org/abs/2612.21511) · [笔记](notes/yang-et-al-2026-fida-bench-deviation-disclosure.md) · [PDF](files/yang-et-al-2026-fida-bench-deviation-disclosure.pdf) |
| **`REF-052`** | *AI Agents Enable Mass Profiling* | Daniel Paleka, Simon Lermen, Guy Galun, Florian Tramèr | 2026-12 | 预印本 | 隐私、记忆与数据流边界 | ✅ 已入正文 (`cited`) | `mass_profiling` | [原文](https://arxiv.org/abs/2612.02638) · [笔记](notes/paleka-et-al-2026-ai-agents-mass-profiling.md) · [PDF](files/paleka-et-al-2026-ai-agents-mass-profiling.pdf) |
| **`REF-053`** | *The AI Risk Repository: A Meta-Review, Database, and Taxonomy of Risks from Artificial Intelligence* | Peter Slattery 等 10 人 | 2026-05 | 同行评审 | 治理、合规与法律责任边界 | 📦 储备归档 (`archived`) | — | [原文](https://doi.org/10.1016/j.patter.2026.101517) · [笔记](notes/slattery-et-al-2026-ai-risk-repository.md) · [PDF](files/slattery-et-al-2026-ai-risk-repository.pdf) |

---

## 3. 本地原件 PDF 与精读笔记档案（9 篇，均已并入 `catalog.json`）

| 编号 | 文献标题 | 原件 PDF | 精读笔记 | 整合状态 |
| :--- | :--- | :--- | :--- | :--- |
| **`REF-001`** | *Mapping Empirical Research on How Chatbot Design Impacts Users* | [PDF](files/ye-ricks-2026-mapping-empirical-research-chatbot-design.pdf) | [MD](notes/ye-ricks-2026-mapping-empirical-research-chatbot-design.md) | `cited` (`ye_ricks`) |
| **`REF-026`** | *Evaluating Sycophancy in Chinese Large Language Models on Factual Questions Derived from Online Search Queries* | [PDF](files/liu-et-al-2026-chinese-llm-factual-sycophancy.pdf) | [MD](notes/liu-et-al-2026-chinese-llm-factual-sycophancy.md) | `cited` (`liu`) |
| **`REF-027`** | *Sycophantic AI decreases prosocial intentions and promotes dependence* | [PDF](files/cheng-et-al-2025-elephant-social-sycophancy.pdf) | [MD](notes/cheng-et-al-2025-elephant-social-sycophancy.md) | `cited` (`science_syco`, `elephant`) |
| **`REF-028`** | *SycoEval-EM: Sycophancy Evaluation of Large Language Models in Simulated Clinical Encounters for Emergency Care* | [PDF](files/peng-et-al-2026-sycoeval-em-clinical-sycophancy.pdf) | [MD](notes/peng-et-al-2026-sycoeval-em-clinical-sycophancy.md) | `cited` (`sycoeval`) |
| **`REF-029`** | 《人工智能应用伦理安全指引 1.0》（SAC/TC260-005） | [PDF](files/tc260-2026-ai-application-ethics-safety-guide.pdf) | [MD](notes/tc260-2026-ai-application-ethics-safety-guide.md) | `cited` (`tc260_005`) |
| **`REF-030`** | *MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers* | [PDF](files/wang-et-al-2026-mcptox-tool-poisoning.pdf) | [MD](notes/wang-et-al-2026-mcptox-tool-poisoning.md) | `out_of_scope`（按 2026-12-22 选题边界排除） |
| **`REF-051`** | *Did Your Agent Tell You? Evaluating Deviation Disclosure in LLM Agents* | [PDF](files/yang-et-al-2026-fida-bench-deviation-disclosure.pdf) | [MD](notes/yang-et-al-2026-fida-bench-deviation-disclosure.md) | `cited` (`fida`) |
| **`REF-052`** | *AI Agents Enable Mass Profiling* | [PDF](files/paleka-et-al-2026-ai-agents-mass-profiling.pdf) | [MD](notes/paleka-et-al-2026-ai-agents-mass-profiling.md) | `cited` (`mass_profiling`) |
| **`REF-053`** | *The AI Risk Repository* | [PDF](files/slattery-et-al-2026-ai-risk-repository.pdf) | [MD](notes/slattery-et-al-2026-ai-risk-repository.md) | `archived`（上游储备） |

---

## 4. 后续文献增补与双向校验指令

1. **新发现研究/标准**：按 [`SCOPE_AND_SCHEMA.md`](SCOPE_AND_SCHEMA.md) 评估后写入 [`catalog.json`](catalog.json)，填写 `guide_integration`；如有 PDF 与精读笔记，归档至 `files/` 与 `notes/`。
2. **写入新版指南正文**：在 [`guide/src/`](../guide/src/)（维护规范见 [`docs/guide-maintenance.md`](../docs/guide-maintenance.md)）更新 `knowledge.py`、`evidence_meta.py` 等文件并同步 `catalog.json` 中的 `guide_integration`。
3. **运行双向门禁**：
   ```bash
   npm run build && npm test
   ```
