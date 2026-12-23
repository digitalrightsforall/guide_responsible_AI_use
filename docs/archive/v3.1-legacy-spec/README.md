# 项目设计规范总纲：Responsible & Safe AI Use (`v3.1`)

- **版本**：`v3.1`（经 Gemini 4 Neon + Claude Opus 5.5 双模型独立评审与代码核验修订）
- **日期**：`2026-12-11`
- **状态**：`Active Spec`（全项目唯一现行设计准绳）
- **适用范围**：内容编辑、信息架构、前端视觉与交互工程、数据 Schema 与 QA 门禁、CN-AI Default Watch 评测项目
- **发起社区**：[「普通人的数字权利」共创社区 (`putongren.org`)](https://putongren.org) · 线上站点 `https://rai.putongren.org`

---

## 一、核心定位：从“系统治理”转向“普通人日常自卫与履责”

传统 **Responsible AI** 站在模型研发商、部署机构与监管者视角，关心“如何造出公平、可解释的 AI 系统”。本项目聚焦 **Responsible & Safe AI Use**：

> **当 AI 已经退入日常工作与生活的默认背景，一个普通人如何在每次交互前守住隐私与控制权边界，又如何在交付成果时经得起第三方核验？**

### v3.1 的战略跃迁（合并原 v3.0 升级与双模型评审修正）
在 v1（44 项技能目录）与 v2（真实判例实证法治化，当前基线 32 起，以 `validate-incidents.js` 输出为准）的基础上，**v3.1 完成两次关键整合升级**：
1. **认知与内容范式升级**：从“要求用户先意识到风险、再去检索工具”升级为**「Default 状态显影 + 关系滑坡拦截 + 减速带与硬停机分野 + 产品开箱默认公开体检」**——帮普通人看见自己原本无感知的默认委托状态。
2. **站内出版物体验升级**：将分散迭代的指南、案例、技能、自检原型与方法论统一进同一套**「三层数字专刊视觉架构（Publication Design System）」**，实现“一套母品牌系统 + 五种任务适配阅读模态”。

> [!NOTE]
> **v3.1 关键修订（来自双模型评审与代码事实核验）**：① 数据基线同步为 32 起案例（18 致责 / 14 受损）与 10 组理论决策映射，并消除“零技能红线”口径混用；② 插入 `Phase 0.5` 现网止血热修（修复 `node -c` 单文件漏检、`verify-guide.js` 空转、`incidents.js` 语言崩溃、10 处乱码与 Tailwind 产物过期）；③ 如实披露 `_vercel/insights` 无 Cookie 聚合统计；④ 精简顶栏为 4 项并将 `CN-AI Default Watch v1.0` 收敛为 4–6 款大陆产品的开关体检与 14 天厂商预通知流程。

---

## 二、Explicit Non-Goals（明确不做的事）

为避免范围蔓延与定位失焦，本规范明确排除以下事项：
- **不做学术论文写作仓库**：理论文献仅作为本项目设计决策的实证锚点与方法论公开依据，不围绕发表学术论文重构产品结构。
- **不做商业认证或官方背书**：所有法规条文映射（PIPL、TC260-005、《人工智能生成合成内容标识办法》等）、技能状态与产品 Default 评测，均属于非营利开源社区基于公开实证的技术观察，不构成法律意见或商业认证。
- **不自研闭源工具或后端账号体系**：坚持纯静态零后端部署（`site/`），**用户自检勾选与对话内容 100% 在本地浏览器运行零上传**；站点仅保留无 Cookie 聚合访问统计（Vercel Web Analytics）并在页面如实披露，技能只精选开源 `SKILL.md` 并为网页端普通用户提供零代码平替做法。
- **不强行把所有风险塞进同一个工具模板**：明确承认“家庭深伪诈骗”“急性医疗/心理危机”“涉密文件”等场景无法靠装 Skill 解决，拒绝制造虚假安全感。

---

## 三、Spec 模块拆分导航（按职责阅读）

| 文档 | 核心主题 | 关键决策与产物 | 主要读者 |
| :--- | :--- | :--- | :--- |
| **[`01-content-and-theory-strategy.md`](./01-content-and-theory-strategy.md)** | **内容策略与理论底座** | 5 种第一视角人机姿势、三点锚定模型、32 案×44 技覆盖审计、减速带 vs 硬停机分野、10 组理论决策映射 | 内容策划、指南作者、社区审校 |
| **[`02-information-architecture.md`](./02-information-architecture.md)** | **网站信息架构与联动策略** | 5 大页面定位、4 项精简主导航与真单源布局、跨实体双向深链、务实双语策略、域名与 SEO 修复 | 产品架构、前端开发 |
| **[`03-visual-and-interaction-system.md`](./03-visual-and-interaction-system.md)** | **视觉与交互设计系统** | 三层出版物架构、`warm` 画布统一、系统优先字体、5 实体视觉语法与“首屏三段”折叠、Modern Web 契约 | UI/UX、前端开发 |
| **[`04-data-schema-and-engineering.md`](./04-data-schema-and-engineering.md)** | **数据契约与工程门禁** | `items.json` / `incidents.json` / `default-scenarios.json` Schema、修复后的逐文件校验门禁、Tailwind 扫描修复与隐私如实披露 | 全栈/脚本维护、PR 审查者 |
| **[`05-cn-ai-default-watch-eval.md`](./05-cn-ai-default-watch-eval.md)** | **本土 LLM & Agent 默认状态评测** | CN-AI Default Watch v1.1（4–6 款大陆产品 D1–D5 开关体检 + 10 条核心探针 + N≥3 多轮采样 + 14 天厂商预通知） | 评测研究员、社区贡献者 |
| **[`06-implementation-roadmap.md`](./06-implementation-roadmap.md)** | **分阶段开发实施路线图** | 增设 `Phase 0.5` 现网止血、拆薄 `Phase 1A/1B` 至 `Phase 4` 的统一排期与可验收门禁 | 项目负责人、执行 Agent |

---

## 四、关联参考档案

- 历史版本演进与被替代关系：[docs/archive/README.md](../archive/README.md)
- 已验证过设计手感的概念原型：[site/prototypes/README.md](../../site/prototypes/README.md)
