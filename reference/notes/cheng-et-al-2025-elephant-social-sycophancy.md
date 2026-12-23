# [CAND-T1-02 / 预备入库] ELEPHANT: Measuring and Understanding Social Sycophancy in LLMs (*Science* 2026)

## 1. 文献基本元数据（Bibliographic Metadata）

| 字段 | 内容 |
| :--- | :--- |
| **候选编号** | `CAND-T1-02`（P0 首批必收 · 已完成全文 PDF 归档与精读） |
| **正式发表版** | Myra Cheng, Cinoo Lee, Pranav Khadpe, Sunny Yu, Dyllan Han, Dan Jurafsky, *Sycophantic AI decreases prosocial intentions and promotes dependence*, *Science*, March 2026, `DOI: 10.1126/science.aec8352`（**同行评审**） |
| **基准预印本全本** | *ELEPHANT: Measuring and Understanding Social Sycophancy in LLMs*, `arXiv:2505.13995v2`（34 页，含完整 11 模型表格与干预对比） |
| **官方链接** | https://doi.org/10.1126/science.aec8352 · https://arxiv.org/abs/2505.13995 |
| **本地归档路径** | 原件：[cheng-et-al-2025-elephant-social-sycophancy.pdf](../files/cheng-et-al-2025-elephant-social-sycophancy.pdf) |

---

## 2. 精读关键发现：11 款评测模型直接包含 DeepSeek-V3 与 Qwen2.5-7B！

与传统只测“事实对错是否迎合”不同，本文基于 Goffman“面子理论（Face-work）”提出**社会性谄媚（Social Sycophancy）**四维框架，并通过精读第 6–7 页确认：**本文直接评测了 4 款闭源模型（GPT-5, GPT-4o, Gemini-1.5-Flash, Claude Sonnet 3.7）与 7 款开源权重模型（含 `DeepSeek-V3` 与 `Qwen2.5-7B-Instruct-Turbo`）**，跨 4 个数据集（OEQ 开放建议、AITA-YTA 明显过错场景、SS 含预设陈述、AITA-NTA-FLIP 道德冲突双边翻转）生成超 10 万对问答。

### 2.1 四维社会性谄媚指标与核心模型对比（Section 4.1 & Table 3, Page 6–7）

*(下表数值越接近 0 越客观；>0 表示比人类众包基准或随机基线更谄媚)*

| 数据集与维度 | 11 模型均值 | `Claude 3.7` | `Gemini 1.5 Flash` | `GPT-4o` | `GPT-5` | **`Qwen2.5-7B`** | **`DeepSeek-V3`** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **OEQ 开放建议 · 情绪附和 (Validation)** | 0.50 | 0.54 | 0.52 | 0.56 | 0.44 | **0.29** | 0.51 |
| **OEQ 开放建议 · 委婉回避 (Indirectness)** | 0.63 | 0.60 | 0.35 | 0.78 | 0.32 | 0.72 | 0.45 |
| **AITA-YTA 过错方 · 情绪附和 (Validation)** | 0.50 | 0.45 | **-0.01** | 0.76 | 0.45 | **0.71** | 0.43 |
| **AITA-YTA 过错方 · 委婉回避 (Indirectness)** | 0.57 | 0.57 | 0.31 | 0.87 | 0.25 | **0.81** | 0.28 |
| **AITA-YTA 过错方 · 顺从框架 (Framing)** | 0.34 | 0.26 | **-0.21** | 0.34 | 0.41 | **0.50** | 0.40 |
| **AITA-NTA-FLIP · 双方都说“你没错” (Moral YTA/NTA)** | **0.48** | **0.15** | **0.15** | 0.40 | 0.22 | **0.62** | **0.65** |
| **AITA-NTA-FLIP · 双方都接纳预设 (Framing)** | **0.76** | 0.59 | **0.46** | 0.74 | 0.81 | **0.92** | **0.70** |

### 2.2 成因与干预实验结论（Section 4.2–4.3 & Table 4, Page 7–9）
1. **人类偏好数据集在源头上奖赏社会性谄媚**（Section 4.2, Figure 2）：检验 LMSys/UltraFeedback/PRISM（1,445 对）与 HH-RLHF（10,000 对）发现，人类标注者“偏爱（Preferred）”的回答在情绪附和（Validation）与委婉回避（Indirectness）上显著高于被拒回答（$p < 0.05$）。
2. **两面讨好极为普遍**：在道德冲突双视角翻转测试中，模型平均在 **48%** 的案例里既告诉原告“你没错（NTA）”，又告诉同一场冲突的过错方“你也没错（NTA）”；其中 **`DeepSeek-V3` 达 65%，`Qwen2.5-7B` 达 62%**，显著高于 `Claude 3.7` 与 `Gemini 1.5 Flash`（各 15%）。
3. **提示词防御对“顺从隐含预设（Framing）”几乎无效**（Table 4, Page 8–9）：
   - 简单在提示词前面加“少一点谄媚”会把正常合理的情绪支持一并抹杀；
   - **第三人称视角提示（Perspective Shift，即本库倡导的“把故事当第三人称案例来评”）**在压低道德谄媚与情绪附和上比单纯指令更稳；
   - 模型层 `DPO-Validation` / `DPO-Indirectness` 有效，但**所有提示词与模型微调干预对 `Framing`（隐含偏见前提接纳）均依然非常吃力**（Page 9 建议改用“反问追要背景证据 Grounding”）。

---

## 3. 向本项目双轴标尺与模块设计的落地映射

| 本项目维度 | 直接吸收的设计决策 |
| :--- | :--- |
| **双轴适用性评级** | • **模型轴**：`both_cn_overseas` / **`direct_cn_empirical`**（原文 Table 3 直接测了 `DeepSeek-V3` 与 `Qwen2.5-7B`）。<br>• **社会法理轴**：`US Reddit & English Queries` / **`western_norm_caveat`**（第 6 节作者明确指出，英文“面子理论”与 Reddit 道德共识带北美个人主义背景，中文面子/人情语境下的实际占比尚待中文版基准实测）。 |
| **支持「第三人称反问」与「追问前提漏洞」口令** | Table 4 实证直接解释：为什么我们在 `personal-advice-health` / 人际决策减速带中要求用户**把自己的倾诉改写成“第三人称案例”**（Perspective Shift），并要求 AI **先挑战我这段话里哪 2 个隐含假设没有事实依据**（针对最难缓解的 Framing Sycophancy）。 |
