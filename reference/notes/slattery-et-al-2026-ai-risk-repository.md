# [REF-053] The AI Risk Repository: A Meta-Review, Database, and Taxonomy of Risks from Artificial Intelligence

## 1. 文献基本元数据（Bibliographic Metadata）

| 字段 | 内容 |
| :--- | :--- |
| **入库编号** | `REF-053`（`archived` · 仅上游文献库储备，暂未并入新版指南正文或 `/evidence/`） |
| **文献标题** | *The AI risk repository: A meta-review, database, and taxonomy of risks from artificial intelligence* |
| **作者与机构** | Peter Slattery、Alexander K. Saeri、Emily A. C. Grundy、Jess Graham、Michael Noetel（Lead contact，`m.noetel@uq.edu.au`）、Risto Uuk、James Dao、Soroush Pour、Stephen Casper、Neil Thompson（MIT FutureTech、University of Queensland、Future of Life Institute、KU Leuven、Harmony Intelligence、MIT CSAIL） |
| **发表期刊与日期** | *Patterns* 7, 101517（Cell Press / Elsevier Inc., CC BY 4.0）· Received 2025-10-23 / Revised 2025-12-11 / Accepted 2026-02-23 / Published online 2026-03-30 / Issue **2026-05-08**（16 页） |
| **资助与利益披露** | 由 Coefficient Giving（原 Open Philanthropy）资助（资助方未参与研究设计或发表）；J.D. 与 S.P. 受雇于 AI 风险评估机构 Harmony Intelligence（非基座模型研发厂商，`vendor_affiliated: false`） |
| **官方链接** | https://doi.org/10.1016/j.patter.2026.101517 · 在线数据库 `http://airisk.mit.edu` · OSF 仓库 `https://doi.org/10.17605/OSF.IO/CET8G` · 预注册 `https://osf.io/egzc8` |
| **本地归档路径** | 原件：[slattery-et-al-2026-ai-risk-repository.pdf](../files/slattery-et-al-2026-ai-risk-repository.pdf)（*Patterns* 正式出版全文 PDF，16 页；所有实证数据均已逐页核验） |

---

## 2. 研究设计与 PRISMA 纳入规模（Methods & Corpus, pp. 3–4, 9–14, Fig. 1–3）

1. **检索与主动学习筛选（ASReview SAFE 四阶段流程，2024-04-04 检索）**：
   - 覆盖 Scopus 与 7 个预印本平台，去重后得 **17,288 篇**唯一文献；
   - 经 ASReview 主动学习筛查 **7,945 篇**（按停止规则排除 9,343 篇），**91 篇**进入全文评估，初步纳入 **43 篇**（检索 21 + 前后向引文追踪 13 + 专家初荐 9）。
2. **持续专家征集补充**：
   - 2024-05 至 2025-03：专家推荐 44 篇，纳入 **22 篇**；
   - 2025-03 至 2025-12：专家推荐 78 篇，纳入 **9 篇**；
   - 最终汇编 **74 份 AI 风险分类框架**（同行评审期刊论文 25 篇、预印本 26 篇、会议论文 8 篇、智库/机构报告 15 篇；**93% 发表于 2020 年之后**），共提取 **1,725 条风险条目**（另有 2 篇文献因未给出可提取的风险类别而被排除）。
3. **质性编码方法（Best-Fit Framework Synthesis）**：
   - 以 Yampolskiy (2016) 与 Weidinger et al. (2022) 为初始种子骨架，迭代归纳出**因果分类法（Causal Taxonomy）**与**领域分类法（Domain Taxonomy）**两套独立维度。

---

## 3. 全文核心实证数据（核对 *Patterns* 原文 Table 1–2, pp. 1–8）

### 3.1 因果分类法（Causal Taxonomy, Table 1, p. 5；共 1,480 / 1,725 条可编码，占比 86%）

| 维度 | 子类分布 | 原文核验细节与勘误备注 |
| :--- | :--- | :--- |
| **责任主体（Entity）** | **AI 系统 42%** · **人类 38%** · 其他/交互模糊 21% | 正文 Highlights、Bigger Picture 与 Results（pp. 1, 2, 5）均明确为 **38%**（注：原文 p. 8 项目符号摘要处有一处笔误写为 "37%"）。 |
| **意图属性（Intent）** | **有意 35%** · **无意 35%** · 其他 30% | 有意滥用与无意失误在现有风险文献中被提及的频次几乎持平。 |
| **发生阶段（Timing）** | **部署后（Post-deployment）62%** · **部署前（Pre-deployment）13%** · 其他 25% | 压倒性多数被记录的 AI 风险聚焦在模型上线交互与真实场景部署之后，而非训练或发布前阶段。 |

### 3.2 领域分类法（Domain Taxonomy, Table 2, pp. 6–8；共 1,506 / 1,725 条可编码，占比 87%）

共设 **7 个一级领域、24 个二级子领域**；各框架覆盖颗粒度差异悬殊，平均仅覆盖 **8 / 24** 个子领域（范围 **1–20**）。其中 **领域 7** 与 **领域 6** 在超过 **75%** 的纳入框架中出现：

| 一级领域 | 二级子领域（节选核验重点） | 与本指南主题关联度 |
| :--- | :--- | :--- |
| **1. 歧视与毒性**（1.1–1.3） | 不公平歧视与偏见、有害/冒犯性内容、不平等表现 | 背景基础风险；与本指南范围边界保持区分。 |
| **2. 隐私与安全**（2.1–2.2） | 隐私侵犯与泄露、AI 系统安全漏洞 | 直接对应 `privacy-memory`（`identity` / `memory`）。 |
| **3. 虚假信息**（3.1–3.2） | 误导/虚假信息、信息生态污染 | 相关背景；非本指南独立章节主轴。 |
| **4. 恶意主体与滥用**（4.1–4.3） | 恶意利用、网络攻击、欺骗/武器化传播 | 仅在用户主动防护视角（如防提示注入）交叉参考。 |
| **5. 人机交互（HCI）**（5.1–5.2） | **5.1 过度依赖与不安全使用（Overreliance and unsafe use）**<br>**5.2 人类能动性与自主权丧失（Loss of human agency and autonomy）** | **直接对齐本指南核心**（`dark-patterns`、`cognitive-agency`）。 |
| **6. 社会经济与环境危害**（6.1–6.6） | 权力集中、劳动力冲击、环境成本等（>75% 框架提及） | 宏观治理坐标。 |
| **7. AI 系统安全、故障与局限**（7.1–7.6） | 包含 **7.5 AI 福利与权利（仅 3% 框架提及）**、**7.6 多智能体风险（7% 框架提及）**（>75% 框架提及领域 7） | 7.6 对应 `agent-autonomy` 的前置系统边界。 |

---

## 4. 双轴适用性、方法论局限与本地档案定位

| 本项目维度 | 评估与使用边界 |
| :--- | :--- |
| **模型生态适用性** | `model_agnostic` → **`high_mechanism_transfer`**：不绑定特定模型评测分数，所归纳的“部署后风险占 62%”“人机交互中过度依赖与自主权丧失”属于跨中美消费级大模型通用风险分类骨架。 |
| **社会与法理适用性** | `Global Meta-Review (English-Only Corpus)` → **`cross_cultural_human_factors`**：原文第 10 页明确排除非英文文献，反映的是全球英语研究与政策框架的**覆盖密度（coverage）**，不能直接当作各国真实事故概率、伤害严重度或法定义务清单；国内落地仍须与 TC260、网信办相关办法及《人工智能安全治理框架》并列对照。 |
| **核心方法论局限（pp. 9–11, 14）** | 1. 仅限英文语料；<br>2. 主体编码由单名研究者完成，未报告独立双人编码者间信度（IRR）；<br>3. 刻意排除单一领域/单一风险专论，因此 24 个子领域的文献占比反映“全栈框架关注度”，而非现实世界风险发生率或交互叠加效应。 |
| **当前入库状态（Option B）** | 按 2026-12-22 用户确认方案 B 设为 `archived` 储备：已在 `reference/catalog.json` 中登记 `REF-053` 并连接至 `REF-009`（NIST AI 600-1）与 `REF-007`（Levels of Autonomy），**暂不修改 `field-guide-DC8wkv/` 指南正文、测评卡或 `/evidence/` 索引**；后续若需新增《总览/风险图谱边界》对照段落，可直接升级为 `cited`。 |
