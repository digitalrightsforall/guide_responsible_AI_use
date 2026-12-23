# 设计规格书：全站 Publication 视觉系统与模块差异化整合架构

- **文档版本**：v1.0
- **日期**：2026-12-04
- **关联资产**：
  - 既有全站样式基线：[site/css/style.css](../../../site/css/style.css)、[site/js/layout.js](../../../site/js/layout.js)
  - 前置概念与交互规范：[2026-12-04-default-visibility-and-dark-pattern-spec.md](./2026-12-04-default-visibility-and-dark-pattern-spec.md)
  - 出版物三层样式层（新增原型）：[site/css/publication-modes.css](../../../site/css/publication-modes.css)
  - 多模态在线交互预览（新增原型）：[site/publication-preview.html](../../../site/publication-preview.html)
  - 真实数据源：[site/data/items.json](../../../site/data/items.json)（44 项技能）、[site/data/incidents.json](../../../site/data/incidents.json)（31 起真实事件）、[site/data/default-scenarios.json](../../../site/data/default-scenarios.json)（5 大场景）

---

## 1. 背景与核心设计张力

### 1.1 现状诊断：同质化模板与局部样式漂移
对当前线上静态站点（`index.html`、`library.html`、`incidents.html`）及最新原型（`default-check.html`）的工程审计表明，现有页面存在两类互补却又互相冲突的问题：
1. **三页同构的 SaaS/文档站模板感**：实务指南（深度叙事阅读）、真实案例库（档案举证与核验）、技能库（高频检索与命令复制）本应服务三种截然不同的认知任务，但目前三页共用了几乎一致的渐变 Hero 区块、大圆角过滤容器与同类卡片网格，导致“书页阅读感”和“档案严肃感”同时被稀释。
2. **新原型的局部令牌漂移**：`site/default-check.html` 为表达“Default 显影 / 减速带 / 硬停机红线”的语义分层，在页面内联 `<style>` 中单独定义了 `.dc-card-amber`、`.dc-card-indigo`、`.dc-card-rose`、`.dc-card-emerald`、`.dc-card-blue`、`.dc-card-slate` 六组自包含表面色，并使用了独立的精简头部。若未来再新增“评测 / 方法论”模块而继续各自为政，全站将分裂为数个互不相干的子站。

### 1.2 核心命题：同一本数字专刊内的多种「阅读模态」
参照 **Our World in Data**（文章 / Grapher 图表 / Data Insights 共享严密品牌壳）、**Deceptive.design**（类型学 / 案例 / 法规强互文）与 **The Markup**（调查报道 / Show Your Work 方法论 / 交互工具）的成熟出版物架构，本规格确立以下核心原则：

> **全站不再追求“所有页面长成一个模板”，也不允许“每个模块各换一套皮肤”，而是用「一套不可动摇的母品牌系统 + 一套跨模块实体视觉语汇 + 四个受控客制化旋钮」，让全站呈现为同一部《负责任与安全使用 AI》数字出版物中的不同栏目（正文、卷宗、工具附录、互动图解与核验报告）。**

---

## 2. 三层架构总览

```text
Layer 1 · Core Brand Invariants（全站不可动摇层，对齐 putongren.org）
  ├─ 统一物理外壳：layout.js 顶底栏、中英切换、深浅色切换、焦点环 (:focus-visible)
  ├─ 单一画布与墨色：全站共享同一套中性画布（冷灰 #f7f9fc 或全局微调的暖纸 #f9f8f6）
  └─ 单一品牌主色：#5e40e0（交互激活、主按钮、核心强调）与克制使用的 .hand-drawn-underline

Layer 2 · Shared Entity Visual Grammar（跨模块统一实体语汇 · 隐形粘合剂）
  ├─ .entity-skill      （技能胶囊：含实时实测状态点 + 统一悬浮/详情触发语义）
  ├─ .entity-incident   （案卷标签：等宽案号/编年标记 + 立场语义点）
  ├─ .entity-redline    （硬停机红线：零技能映射 / 不可技术化委托警示）
  ├─ .entity-dimension  （四大实务追问 / RAIL 维度映射标签）
  ├─ .entity-citation   （核验等级 / 证据来源胶囊）
  ├─ 统一语义表面令牌    （--pub-sem-{amber,indigo,rose,emerald,blue,slate}-*，收口 .dc-card-*）
  └─ 统一深度查看协议    （轻预览走边注/行内展开；深查看统一走原生 <dialog closedby="any">）

Layer 3 · Controlled Page Modes（<body data-mode="..."> · 四大旋钮受控客制化）
  ├─ editorial   → site/index.html         （专刊正文：65-68ch 窄栏去卡片 + 右侧边注槽 + 角色路径）
  ├─ dossier     → site/incidents.html     （实证卷宗：紧缩档案头 + 联动分布条 + 低圆角案卷行）
  ├─ catalog     → site/library.html       （工具附录：宽屏检索栅格 + 关联判例反链 + 一键复制）
  ├─ interactive → site/default-check.html （互动图解：对照显影 + 对话照妖镜 + 实时滑坡仪表）
  └─ audit       → 规划中：CN-AI Default Watch & Show Your Work 方法论专页
```

---

## 3. Layer 1：全站不可动摇层（Core Brand Invariants）

为确保读者在任何模块间跳转都明确身处同一本出版物，以下四项作为硬性约束，任何页面级样式不得覆盖：

1. **统一外壳与空间锚点（Shell & Orientation）**
   - 桌面端顶栏（`h-16 sm:h-20`、`nav-glass`）、移动端快捷子导航（`#site-mobile-nav`）、全站页脚（`#site-footer`）、主题切换（`#theme-toggle`）与双语切换（`#lang-toggle`）全站共享同一套交互与布局骨架（由 `scripts/sync-layout.js` 与 `site/js/layout.js` 维护）。
   - 互动专题页（`default-check.html`）在并入正式导航后，必须接入同一顶底栏，只通过子标题/面包屑表明所属栏目，不另起异构导航栏。
2. **单一中性画布与深浅色阶（Single Canvas & Ink）**
   - **严禁**出现“指南页用暖黄纸、案例库用冷蓝灰、技能库用纯白”的割裂感。整站仅允许使用一套全局画布变量：
     - **基线方案 A（`data-canvas="cool"`，现行基线）**：浅色 `#f7f9fc` / 深色 `#0d1117`；
     - **备选方案 B（`data-canvas="warm"`，出版纸感微调）**：浅色 `#f9f8f6` / 深色 `#111317`。
   - 是否从 A 切换到 B 属于**整站一次性全局决策**，切换后所有页面同步生效。
3. **单一品牌主交互色（Primary Brand Hue）**
   - 品牌紫 `--primary: #5e40e0`（深色模式容器紫 `--primary-container: #c3b8ff`）保持为全站唯一主交互色（导航激活、当前 Tab 下划线、主操作按钮、选中筛选态）。
   - `.hand-drawn-underline` 仅用于最核心的一级观点标注，避免所有页面标题机械重复。
4. **一致的的无障碍与状态色边界**
   - 保留 `2px` `:focus-visible` 焦点环与最小 `44×44px` 触控热区。
   - 语义色（琥珀警告、玫瑰红线、翠绿实测通过、深蓝信息）**只用于表达真实状态与证据等级**，不用于装饰性营销渐变。

---

## 4. Layer 2：跨模块统一实体语汇（Shared Entity Grammar）

全站各模块围绕五类高频实体展开互文。只要这五类实体在全站拥有**唯一且稳定**的视觉语法，不同版面之间就能形成强烈的系统咬合感：

| 实体类名 | 语义定位 | 视觉与排版特征 | 跨页联动行为 |
| :--- | :--- | :--- | :--- |
| `.entity-skill` | `items.json` 中的 44 项开源技能 | 圆角胶囊（`9999px`）、前置状态圆点（🟢即用 / 🟡需依赖）、等宽或紧凑加粗技能名 | 在 `editorial` 悬浮/点击优先联动右侧边注；点击展开完整命令 `<dialog>`；在 `dossier` 直接作为对策锚点 |
| `.entity-incident` | `incidents.json` 中的 31 起实案 | 低圆角档案标牌（`0.45rem`）、左侧语义色点（玫瑰红=违规受罚 / 靛蓝=权益受损）、等宽案号/日期角标 | 在 `editorial` 中支持边注摘要查看；在 `catalog` 中以「关联 N 起判例」形式反链回档案 |
| `.entity-redline` | 不可技术化委托的硬停机边界（含 4 起零技能映射案件） | 高对比玫瑰红微底框 + 明确 `硬停机 / 0 Skill` 标记，杜绝与普通技能混排 | 在 `dossier` 与 `interactive` 中强制与 `.entity-skill` 分区隔离呈现 |
| `.entity-dimension` | 四大实务追问 / RAIL 四维度 | 极轻中性描边标签，带序号或维度缩写（`Q1`–`Q4`） | 贯穿指南章节、案例筛选与技能分类的统一分类键 |
| `.entity-citation` | 案号、法规、研究文献与核验等级 | 等宽小字号（`--pub-font-mono`）+ 外部可核验标记 | 明确区隔“已核验生效裁判 / 在案调查 / 技术合规映射声明” |

### 4.1 `.dc-card-*` 语义表面收口规范
将 `site/default-check.html` 中散落的 `.dc-card-amber`、`indigo`、`rose`、`emerald`、`blue`、`slate` 收口为 Layer 2 全局语义表面令牌 `.pub-sem-surface--{variant}`，通过 `--pub-sem-*-bg` 与 `--pub-sem-*-border` 统一管理亮色与 `.dark` 对比度，供 `interactive`、`editorial`（callout 块）与 `audit`（评级块）共用。

### 4.2 统一深度详情协议（轻量边注 + 原生 `<dialog>`）
- **轻量预览不打断阅读**：在长文场景中，点击或聚焦技能/案卷胶囊优先更新桌面端**右侧边注槽（Sidenote Rail）**；移动端则就地切换边注卡或直接触发轻量抽屉/弹窗。
- **深度操作统一使用原生 `<dialog closedby="any">`**（`.pub-dialog`）：承载命令复制、网页版平替做法、局限性边界、案卷完整事实与一手来源链接，利用原生 `::backdrop` 与 `overscroll-behavior: contain` 彻底解决底层页面滚动穿透问题。

---

## 5. Layer 3：受控客制化旋钮与五大页面模态

在不触碰 Layer 1 与 Layer 2 的前提下，各个模块仅通过以下 **4 个受控旋钮** 拉开认知体验差异：

| 旋钮 | `editorial`（实务指南） | `dossier`（真实案例库） | `catalog`（技能工具库） | `interactive`（Default 自检） | `audit`（公开评测 · 规划中） |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. 网格与留白** | 3 栏：`220px` TOC + `68ch` 正文 + `280px` 边注槽；高留白 | 紧缩档案头 + 联动分布条 + 1-2 栏紧凑卷宗列表 | 宽屏筛选区 + 3 栏高密度卡片栅格 | 分步对照流（双栏显影 → 照妖镜 → 自测条） | 固定评测矩阵表 + 可折叠探针与证据抽屉 |
| **2. 容器材质与圆角** | **正文去卡片化**，靠留白与 `1px` 细分割线组织章节；允许破栏大框 | **低圆角档案感**（`0.5rem`），左侧 `3px` 立场色带替代厚重阴影 | **可拿取的工具卡**（`1rem` 圆角），悬停轻抬升与一键复制带 | 语义表面面板（`.pub-sem-surface--*`）明确区分“诱导/稳态/红线” | 数据表格细线边界 + 快照日期印章感 |
| **3. 字体角色重心** | 可选开启**出版衬线标题/拉引引言**（`data-type="editorial-serif"`），正文保持清晰无衬线 | 无衬线标题 + **高频等宽案号/日期/效力等级** | 无衬线标题 + **高频等宽 CLI 命令与标准号** | 清晰无衬线引导语 + 对话气泡高亮对比 | 等宽版本号/日期快照 + 三档客观标记 |
| **4. 辅助语义色** | 极克制紫/蓝（仅在破栏方法论或红线框出现警示色） | 玫瑰红（违规致责）× 靛蓝（权益受损）× 红线角标 | 翠绿/琥珀（实测运行状态点） | 蓝（默认显影）× 琥珀（减速带）× 玫瑰红（硬停机） | 绿（默认保护）× 黄（有摩擦）× 红（默认暴露） |

### 5.1 各模态关键交互升级点

1. **`editorial`（改造 `site/index.html`）**
   - **出版物刊头替代营销 Hero**：压缩顶部首屏高度，改为「专刊徽记 + 标题 + 副题 + 一行实时数据与核验说明栏（44 技能 · 31 实案 · 4 零技能红线）」。
   - **EFF 风格「按角色分流阅读路径（Reading Playlists）」**：在刊头下方提供轻量切换条（全篇导读 / 高校师生 / 软件开发者 / 内容创作者 / 普通家庭），高亮对应优先章节与核心技能，降低 35 分钟长文的入口焦虑。
   - **右栏边注槽（Sidenote Rail）**：桌面宽屏（`>= 1280px`）下，文内点击 `.entity-skill` 或 `.entity-incident` 时在右侧与当前视口齐平的边注槽呈现“核心结论 + 1 行命令/案号 + 展开完整详情按钮”，实现 Distill/Tufte 式无打断批注阅读。
   - **Show Your Work 方法论破栏块**：嵌入“筛选准则与零技能边界”的透明说明，增强公共研究公信力。

2. **`dossier`（改造 `site/incidents.html`）**
   - **交互式堆叠分布条（Interactive Stacked Distribution Bar）**：位于紧缩档案头下方，直接基于 `incidents.json` 实时统计并渲染三组可点击分布：
     - `18 起` 违规使用被追责（`irresponsible_user_sanctioned`）
     - `13 起` 使用者权益受损（`user_rights_infringed`）
     - 同步标示 `4 起` **零技能映射红线**（`countermeasure_skills` 为空）
     点击分布条段直接联动下方筛选，替代纯静态数字卡。
   - **卷宗行（Dossier Row）**：优先露出等宽案号、效力等级、司法/行政机关、核心教训；下方明确分叉为“可防御技能胶囊”或“⛔ 零技能映射红线（纯法律/线下核验）”。

3. **`catalog`（改造 `site/library.html`）**
   - **反向关联判例徽章（Bidirectional Incident Back-links）**：在构建或前端加载时反向聚合 `incidents.json` 中 `links.countermeasure_skills` 的引用关系，每张技能卡直接显示 `关联 N 起真实判例`，点击即可在 `<dialog>` 中直达对应案卷摘要并跳转到 `dossier`。
   - 保留并强化“客户端真实适配标签”“网页版平替做法”和“一键复制命令”的高效工具体验。

4. **`interactive`（收口 `site/default-check.html`）**
   - 全面迁入 Layer 1 外壳与 Layer 2 语义表面令牌；保留 5 场景单行横向滚动 Tabs、对话切片照妖镜、滑坡自测开关与 `speedbump / hybrid / redline` 底栏分野。
   - 支持作为“破栏互动部件”未来直接嵌回 `index.html` 对应章节。

---

## 6. 分阶段实施与验收路线图（零破坏演进）

| 阶段 | 目标与交付物 | 涉及范围 | 验收门禁 |
| :--- | :--- | :--- | :--- |
| **Phase A（本轮交付）** | 确立 3 层规范并搭建真实数据驱动的**多模态交互预览原型** | 新增本 spec、`site/css/publication-modes.css`、`site/publication-preview.html`（**零修改现网页面**） | `npm test` 通过；预览页 JS/CSS 语法无误；桌面/移动端与深浅色可验证“整站一致性 + 4 模态差异” |
| **Phase B（全局样式收口与 `default-check` 正式并网）** | 将 `publication-modes.css` 令牌合入正式站，让 `default-check.html` 接入 `layout.js` 外壳并完成英文版 | `site/css/style.css`、`site/default-check.html`、`site/js/layout.js`、`scripts/sync-layout.js` | `npm test` & `npm run build` 通过；中英双语一致 |
| **Phase C（`incidents` 与 `library` 档案/附录升级）** | 上线联动分布条、低圆角卷宗行、反向判例关联徽章及统一原生 `<dialog>` | `site/incidents.html`、`site/js/incidents.js`、`site/library.html`、`site/js/library.js` | 全量 31 案 + 44 技能双向互链零死链 |
| **Phase D（`index` 专刊正文升级 + `audit` 评测模块）** | 压缩 `index.html` 刊头、加入桌面右侧边注槽与角色阅读路径；启动 `CN-AI Default Watch` 试点页 | `site/index.html`、`site/js/guide.js`、新增 `audit` 页面 | `npm test`、`npm run test:remote`、`npm run build` 全绿 |
