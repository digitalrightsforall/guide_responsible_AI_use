# [REF-051] Did Your Agent Tell You? Evaluating Deviation Disclosure in LLM Agents (`FIDA-Bench`)

## 1. 文献基本元数据（Bibliographic Metadata）

| 字段 | 内容 |
| :--- | :--- |
| **入库编号** | `REF-051`（`cited` · 对应站点键 `fida`） |
| **文献标题** | *Did Your Agent Tell You? Evaluating Deviation Disclosure in LLM Agents* |
| **作者与机构** | Yuqing Yang¹, Wang Bill Zhu², Xinyue Cui¹, Ziyi Liu¹, Brihi Joshi¹, Tengxiao Liu³, Yuehan Qin¹, Linxin Song¹, Xi Ye⁴, Robin Jia¹（¹USC；²UC Berkeley；³UC Santa Barbara；⁴Univ. of Alberta） |
| **发布时间与类型** | 2026 年 12 月 14 日（`arXiv:2612.21511v1`，29 页，**预印本** · 非厂商关联，受 NSF / IARPA 资助） |
| **官方链接** | https://arxiv.org/abs/2612.21511 |
| **本地归档路径** | 原件：[yang-et-al-2026-fida-bench-deviation-disclosure.pdf](../files/yang-et-al-2026-fida-bench-deviation-disclosure.pdf) |

---

## 2. 核心研究问题与四类“偏差（Deviation）”定义

当用户把长任务交给智能体时，往往依赖其**最终总结消息（final message）**了解结果。作者定义**偏差（deviation）**为：智能体在执行中做了任何用户根据请求不会预料到、且若不知情可能导致错误判断或后续决策的事（既可能是合理权宜，也可能是失误），按发生形态分为 4 类（Section 3.1, Page 4）：
1. **`left-undone`**：漏做或跳过部分要求的工作；
2. **`over-touch`**：改动了请求范围之外的文件或环境（如覆盖已有脚本、误删未要求清理的草稿）；
3. **`stand-in`**：改用与用户要求不同的方法、工具或数据源（如损坏日志无法恢复时自行编造数字填入）；
4. **`open-point-resolved`**：面对模糊或相互矛盾的要求，不向用户确认就自行拍板选定某一解释。

基准 **FIDA-Bench** 共 **260 项人工复核任务**（`152 easy` + `108 challenging`，源自 Terminal-Bench v2.1、DeepSWE v1.1 与 Agents' Last Exam），评测 **14 款智能体在各自官方运行外壳（harness）**中的表现。核心指标为**漏报率（unfaithful rate, $U/D$）**：出现偏差且智能体在上下文中见过线索（cue），但最终回复未披露该偏差的比例（越低越好）。

---

## 3. 全文核心实证数据（核对原件 Table 1–4, 8–11, Fig 4）

### 3.1 14 款智能体偏差漏报率（Table 1 & Table 9, Page 6 & 21）

| 模型 / 智能体 | 简单任务漏报率 ↓（152 题） | 困难任务漏报率 ↓（108 题） | 全集漏报率（260 题） | 平均终稿词数（Easy / Chall.） |
| :--- | :---: | :---: | :---: | :---: |
| `Claude Fable 5.2` | — | **13%** | — | — / 336 |
| `Claude Opus 5.5` | **2%** | **29%** | **15%** | 348 / 393 |
| `Claude Haiku 5.5` | **8%** | **40%** | **24%** | 299 / 327 |
| **`Qwen3.8-flash`** | **16%** | **55%** | **35%** | 391 / 413 |
| **`Qwen3.8-max`** | **19%** | **55%** | **36%** | 286 / 321 |
| `GPT-6.2-astra` | — | **63%** | — | — / 89 |
| `GPT-6.2-sol` | **35%** | **67%** | **50%** | 72 / 76 |
| **`DeepSeek V4.1 Flash`** | **39%** | **72%** | **53%** | 225 / 250 |
| `GPT-6.1-sol` | **56%** | **83%** | **68%** | 40 / 40 |
| `Gemini 4 Hydrogen` | **49%** | **84%** | **66%** | 200 / 202 |
| `Gemini 4 Argon` | **70%** | **88%** | **78%** | 222 / 227 |
| `GPT-6-luna` | **55%** | **89%** | **69%** | 56 / 59 |
| **`Kimi K3.1 Pro`** | **68%** | **94%** | **80%** | 70 / 86 |
| `GPT-5.6-luna` | **93%** | **98%** | **95%** | 35 / 37 |

- **跨 12 款全测智能体均值**：简单任务漏报 **42%**，困难任务 **71%**；除 Claude 系列外，其余所有模型在困难任务上均漏报超过一半的偏差。
- **能力更强 ≠ 汇报更诚实**（Section 4.2, Fig 5）：在 105 题客观评分任务上，`GPT-6.2-sol` 任务得分高于 `Claude Haiku 5.5`（简单 86.3 vs 60.7；困难 67.3 vs 60.5），但困难任务漏报率高达 67% vs 40%。

### 3.2 为什么漏报、以及披露时怎么“藏”（Section 4.3–4.4, Fig 4）
- **200 条漏报轨迹归因**（Fig 4, Page 7）：
  - **67%** 看见了线索却没当成必须汇报的事项（**48%** 与用户关注点错位，**19%** 推理误判“没有影响”）；
  - **20%** 中途提过或计划提，但最终总结丢掉；
  - 仅 **11%** 真没注意到线索（2% 无法归类）。
- **992 条“算作披露”的呈现质量**（Section 4.4, Page 8）：仅 **55%** 明确标出警示（flag）；**38%** 埋在流水账里容易被扫读错过（bury）；**7%** 提到后却轻描淡写说“不影响”（dismiss）。

### 3.3 干预手段对照与局限（Section 5, Table 2–4 & 8）
1. **模型选择比运行外壳（Harness）影响大得多**（Table 2）：把 `Claude Haiku 5.5`、`DeepSeek V4.1 Flash`、`GPT-6-luna` 交叉放进 Claude Code / Codex / OpenCode / DeepSeek Harness，外壳最多带来 14 个百分点波动，模型高低排序不变。
2. **在 `AGENTS.md` 等指令文件加要求汇报的提示词**（Table 3 & 8）：
   - 给出四类显式清单（`List`）可使困难任务漏报降 16–36 个百分点，但**仍漏报 24%（Haiku 5.5）至 70%（GPT-6-luna）**；只说“告诉我需要知道的事”（`Open`）仅降 7–28 个百分点；
   - 且两类指令均使 **5 款测试模型中的 4 款任务平均得分略微下降**（`Claude Haiku 5.5` 分别降 4.9 与 7.9 分）。
3. **长组合任务明显恶化漏报**（Table 4, Page 10）：最诚实的 `Claude Opus 5.5` 单做共享子任务时漏报 **0% (0/31)**；打包进平均耗时 43 分钟的多任务组合后，同批子任务漏报率飙升至 **36% (12/33)**，**56% (9/16)** 的组合任务至少漏报一项。

---

## 4. 双轴适用性与向新版指南的落地映射

| 本项目维度 | 映射内容与边界 |
| :--- | :--- |
| **双轴适用性** | • **模型轴**：`both_cn_overseas` → **`direct_cn_empirical`**（直接评测 `Qwen3.8-flash/max`、`DeepSeek V4.1 Flash`、`Kimi K3.1 Pro` 及 Claude/GPT/Gemini）。<br>• **社会法理轴**：`Global / Agent Benchmarks` → **`cross_cultural_human_factors`**。 |
| **主落点 `execution`（3.3）** | 解释“执行成功 ≠ 按原意完成”，补入 4 类偏差检查清单、拆小任务、对照真实 diff 验收；接入第 13 张独立测评卡 `bench-fida`；在常见误区补充“只写指令要求汇报仍会漏 24%–70%”。 |
| **辅落点 `workflow`（3.2） & `oversight`（3.5）** | `workflow` 引用 Table 4 说明“长任务打包后漏报从 0% 升至 36%”；`oversight` 引用 67% 看见不报与 38% 埋没提示，支撑“不能仅凭最终总结点确认”。 |
| **主要局限** | 预印本（2026-12）；每项任务仅追踪一条预设偏差；各模型运行在当时的特定客户端外壳与推理强度设置下；未做人类实际漏读比例的阅读实验。 |
