# 中文一手信源专项检索与核验报告（Workstream 2）

- **检索与核验日期**：2026-12-15
- **定位**：专门补齐 Round 1 候选池中“中文生态与国内法规/智库报告”的一手官网直链，并拓展高价值中文法学、监管司法与社会调查文献，全部执行 HTTP 状态码与标题/DOI 核验。
- **工具运行实况说明（Fail Loud）**：
  - 尝试调用 `wechat-article-search` 技能脚本（`search_wechat.js`）检索微信公众号文章，但运行返回两项环境阻断：① 本地未全局安装 `cheerio`；② `https://weixin.sogou.com/weixin?...` 请求报错 `unable to get local issuer certificate`（未绕过或安装全局包）。
  - 因此本报告所有中文信源均通过 `search_web` 定位候选地址，再由 Python `urllib` / `curl` 直接请求官网解析跳转并核验 `HTTP 200` 与页面 `<title>` / `Content-Type`，或通过 `Crossref API` 核验 DOI。

---

## 1. Round 1 待补直链条目的核验结果

| 候选编号 | 文献 / 法规名称 | 一手核验结果 | 已确认官方直链 & 状态 |
| :--- | :--- | :--- | :--- |
| **`CAND-T2-03`** | 《人工智能拟人化互动服务管理暂行办法》（五部门令第 21 号，2026-04-10 公布，2026-07-15 施行） | ✅ **已补齐官网直链** | https://www.cac.gov.cn/2026-04/10/c_1777558395023172.htm （`HTTP 200`，页面标题确认） |
| **`CAND-T2-05`** | 中国信通院×中国政法大学《智能体治理研究报告（2026年）》（2026-09） | ✅ **已补齐官网直链 PDF** | https://www.caict.ac.cn/kxyj/qwfb/ztbg/202609/P020260916574260931247.pdf （`HTTP 200`，`application/pdf`，1.4 MB） |
| **`CAND-T5-03`** | 中国青少年研究中心全国中小学生 AI 使用专题调研（7 省市 n=8,563；孙宏艳等） | ✅ **已补齐权威报刊直链** | https://zqb.cyol.com/pad/content/202603/26/content_423920.html （《中国青年报》2026-03-26 第08版，`HTTP 200`） |
| **`CAND-T2-04`** | 南都数字经济治理研究中心《生成式AI落地应用：透明度测评与案例分析报告（2025）》（含 2024 年 15 款大模型透明度测评延续） | ⚠️ **仅媒体报道核验，缺报告 PDF 原件** | 确认 2024 年版为《生成式AI用户风险感知与信息披露透明度报告（2024）》（第八届论坛），2025 年版为《生成式AI落地应用：透明度测评与案例分析报告（2025）》（118 起案例、15 款国产大模型 5 维 20 项测评），暂未定位到免费公开 PDF 原文，入库须标 `metadata_verified` 或暂留待补 |
| **`CAND-T5-04`** | 阿里研究院×浙江开放大学《2025“银发+AI”应用趋势报告》（n=5,557） | ⚠️ **仅报道摘要核验，缺官方直链 PDF** | 确认报告约 64–65 页、在浙江老年开放大学体系回收 5,557 份问卷；暂未定位到免费官网直链 PDF（多见于第三方研报平台），保留在候选池 `P1 备选` 供核验 |

---

## 2. 本轮新增发现的中文法学、司法与比较法高价值信源

### `CAND-CN-01` · 最高人民法院《关于依法审理涉人工智能纠纷案件的意见》（法发〔2026〕10号） `[P0 首批必收]`
* **来源徽章**：`智库/官方司法规范`（中华人民共和国最高人民法院）· 非厂商关联
* **发布时间**：2026-09-07（全文件 5 部分 24 条）
* **官方核验链接**：https://www.court.gov.cn/zixun/xiangqing/511111.html （最高法答记者问官方页，`HTTP 200` 核验）
* **主题映射**：主 `liability-governance` / 次 `dark-patterns`, `privacy-memory`
* **核心规范内容**：
  1. **人格权侵权**：明确未经自然人同意擅自使用声音、肖像训练或生成可识别虚拟形象构成侵权。
  2. **AI 幻觉与诉讼核实义务**：明确诉讼参与人对 AI 生成的诉讼文书与案例检索报告**负有认真核实义务**，提交法庭须如实说明并对真实性承担责任。
  3. **大数据杀熟与算法欺诈**：将算法歧视、大数据杀熟、网络“开盒”及利用 AI 捏造事实虚假诉讼纳入司法规制。
* **双轴适用性**：`model_agnostic` → `high_mechanism_transfer`；`China` → **`cn_native_context`**。
* **建议连线**：`builds` → 站内 `case-court-fake-citation-tongzhou-2025`、`case-court-fake-citation-yichang-2026`、`case-ai-voice-bj-2023`。

### `CAND-CN-02` · 姚佳：《生成式人工智能服务提供者的注意义务》 `[P0 首批必收]`
* **来源徽章**：`同行评审`（《法学论坛》2026 年第 3 期，CSSCI 法学核心）· 非厂商关联
* **作者与单位**：姚佳（中国社会科学院大学法学院教授）
* **官方核验链接**：https://law.ucass.edu.cn/info/1985/8676.htm （中国社科院大学法学院官网论文摘要页，`HTTP 200` 核验）
* **主题映射**：主 `liability-governance` / 次 `cognitive-agency`
* **核心法理发现**：论证生成式 AI 服务提供者因持续开启“幻觉”等固有风险且具控制力而负有注意义务；提出将传统“人类行为合理性”的理性人标准拓展至**“人机交互系统的整体安全性”**，并构建**技术特性维度（防幻觉/模型缺陷）—非技术运营维度（安全管控/合规提示/隐私保护）—程序维度（算法透明/标识/投诉处置）**三类注意义务体系。
* **双轴适用性**：`model_agnostic` → `high_mechanism_transfer`；`China` → **`cn_native_context`**。
* **建议连线**：`builds` → `REF-016`（Green 2022）、`REF-017`（Crootof 2023），将西方“反单纯人工把关甩锅”推进为中国侵权法上的提供者类型化注意义务。

### `CAND-CN-03` · *The Regulation of Generative AI in China*（Rogier Creemers, Oxford Handbook 2025） `[P1 备选]`
* **来源徽章**：`同行评审`（*The Oxford Handbook of the Foundations and Regulation of Generative AI*, Oxford University Press, 2025-04）· 非厂商关联
* **核验链接**：https://doi.org/10.1093/oxfordhb/9780198940272.013.0039 （`Crossref API` 核验）
* **主题映射**：主 `liability-governance`
* **核心内容**：系统向英文学界解析中国生成式 AI 纵深监管体系（算法推荐、深度合成与生成式 AI 暂行办法的协同机制），便于在本库双语页面向国际读者解释中国合规与欧美路径的结构差异。
* **双轴适用性**：`model_agnostic` → `high_mechanism_transfer`；`China / Comparative` → **`cn_law_distinct_or_stricter`**。

---

## 3. 中文实证检索中的真实缺口确认（待用 Prompt B/C 继续攻坚）

1. **CNKI 闭源中文期刊（如“默认同意”“消费暗黑模式”实证文章）的自动化获取受限**：本会话无 CNKI 机构全文权限，除官网公开摘要页（如《法学论坛》姚佳教授一文）外，其余 CSSCI 论文的精确页码与全文实验细节需通过 Prompt B 在高校图书馆/知网检索后人工补齐。
2. **微信生态首发智库报告的直链提取受阻**：由于 `search_wechat.js` 缺依赖且触发 `weixin.sogou.com` TLS 证书阻断，南都《生成式AI落地应用：透明度测评与案例分析报告（2025）》与部分机构公众号长文尚未拿到免登录直链 PDF。
