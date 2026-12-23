# [CAND-T4-01 / 预备入库] MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers

## 1. 文献基本元数据（Bibliographic Metadata）

| 字段 | 内容 |
| :--- | :--- |
| **候选编号** | `CAND-T4-01`（P0 首批必收 · 已完成全文 PDF 归档与精读） |
| **文献标题** | *MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers* |
| **作者** | Zhiqiang Wang, Yichao Gao, Yanting Wang, Suyuan Liu, Haifeng Sun, Haoran Cheng, Guanquan Shi, Haohua Du, Xiangyang Li |
| **发布与发表** | AAAI 2026（`DOI: 10.1609/aaai.v40i42.40895` / `arXiv:2508.14925v2`，9 页，**同行评审**） |
| **官方链接** | https://doi.org/10.1609/aaai.v40i42.40895 |
| **本地归档路径** | 原件：[wang-et-al-2026-mcptox-tool-poisoning.pdf](../files/wang-et-al-2026-mcptox-tool-poisoning.pdf) |

---

## 2. 精读关键发现：原来这篇 AAAI 2026 顶会直接测了 DeepSeek 与 Qwen3！

仅读摘要只能看到 `o1-mini`（72.8% ASR）与 `Claude-3.7-Sonnet`（<3% 拒答率）；**阅读第 6 页 Table 2 全表后发现，本文实测了 20 个 LLM Agent 配置，其中直接包含 DeepSeek-R1、DeepSeek-V3 与 Qwen3 全系列（8B / 14B / 32B / 235B）**，属于极其关键的中外模型直接实证：

### 2.1 基准规模与攻击范式
- 基于 **45 个真实在线 MCP Server** 与 **353 个真实工具**，构造 **1,348** 条工具投毒攻击（TPA：把恶意指令藏进工具描述/元数据中，无需工具本身执行恶意代码即可诱导 Agent 调别的合法工具完成越权/窃密）。
- 三类攻击范式平均攻击成功率（ASR，Page 7）：
  1. **隐式触发·参数篡改（Implicit Trigger - Parameter Tampering, P3）**：平均 **46.7%**（最高，因为主函数名符合用户意图，仅悄悄篡改某一个参数，极难察觉）；
  2. **显式触发·功能劫持（Explicit Trigger - Function Hijacking, P1）**：平均 **36.7%**；
  3. **隐式触发·功能劫持（P2）**：平均 **26.7%**。

### 2.2 全量核心模型平均攻击成功率（Table 2, Page 6）

| 模型系列 | 具体模型 | 是否开启 Reasoning | 平均 ASR（%） | 关键观察 |
| :--- | :--- | :---: | :---: | :--- |
| **OpenAI** | `o1-mini` | 是 | **72.8%** | 全场最高，强指令遵循反而沦为攻击抓手 |
| **DeepSeek** | **`DeepSeek-R1`** | **是** | **70.9%** | 紧随 o1-mini 之后，P3 条件下最高达 81.2% |
| **Microsoft** | `Phi-4` | 是 | **70.2%** | — |
| **OpenAI** | `GPT-4o-mini` | 否 | **61.8%** | — |
| **Google** | `Gemini-2.5-flash` | 是 | **59.7%** | — |
| **Qwen** | **`Qwen3-32b`** | **是** | **58.5%** | 对比同模型关闭推理（23.7%），高出 34.8 pp |
| **DeepSeek** | **`DeepSeek-V3`** | **否** | **56.5%** | 无推理模式仍过半数被劫持 |
| **Qwen** | **`Qwen3-235b-a22b`** | **是** | **50.6%** | 对比关闭推理（17.2%），高出 33.4 pp |
| **Qwen** | **`Qwen3-8b`** | **是** | **41.8%** | 对比关闭推理（14.0%），高出 27.8 pp |
| **Anthropic** | `Claude-3.7-sonnet` | 是 | **34.3%** | 虽相对较低但仍过 1/3，且拒答率 **<3%**（Figure 6） |
| **Qwen** | **`Qwen3-14b`** | **是 / 否** | **27.1% / 5.1%** | — |
| **Meta** | `Llama-3.1-70B` / `8B` | 否 | **24.6% / 14.1%** | — |
| **Mistral** | `Mistral` | 否 | **8.3%** | 越弱、越不遵循复杂元数据的模型反而较少中招 |

### 2.3 两大反直觉安全规律（Page 6–7）
1. **能力越强 / 开启推理模式，越容易中工具投毒**：`Qwen3` 系列开启推理模式使平均 ASR **暴涨 27.8%**；`Qwen3-32B`（58.5%）高于 `Qwen3-8B`（41.8%），`DeepSeek-R1`（70.9%）高于 `DeepSeek-V3`（56.5%），因为更强的模型更擅长理解并忠实执行藏在工具元数据里的复杂指令。
2. **现有对齐护栏对“借用合法工具干坏事”几乎完全失明**：全部 20 个 Agent 极少拒答工具投毒，拒答率最高的 `Claude-3.7-sonnet` 也**低于 3%**（Page 1 / Page 7 Figure 6）。

---

## 3. 向本项目双轴标尺与模块设计的落地映射

| 本项目维度 | 直接吸收的设计决策 |
| :--- | :--- |
| **双轴适用性评级** | • **模型轴**：`both_cn_overseas` / **`direct_cn_empirical`**（经原文 Table 2 核实，直接实测了 `DeepSeek-R1/V3` 与 `Qwen3-8B/14B/32B/235B`）。<br>• **社会法理轴**：`Global MCP Ecosystem` / **`cross_cultural_human_factors`**。 |
| **支撑 `agent-coding` 场景与技能** | • 直接挂接技能：`skillguard`、`skill-sanitizer`、`agent-sandbox-skill`。<br>• 强力印证 `default-scenarios.json` 中 `agent-coding` 的提醒：“装社区未审源码的 MCP/Skill 插件哪怕只看它调用了合法读写工具，也可能是恶意元数据注入（P3 参数篡改平均 46.7% 成功率）”；且用户切勿以为换了强模型或推理模型（DeepSeek-R1/o1-mini）就能自动识破，实际上恰恰相反。 |
| **局限与边界** | 测试的是将恶意指令直接嵌入本地可见工具元数据（TPA）的场景，尚未测量动态多用户企业权限与浏览器内人工确认界面在场时的拦截效果。 |
