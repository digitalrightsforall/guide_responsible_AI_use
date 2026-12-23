# 03 · 视觉与交互设计系统（Publication Design System）

- **版本**：`v3.1`
- **日期**：`2026-12-11`
- **状态**：`Active Spec`
- **适用范围**：全站 CSS 令牌（[style.css](../../site/css/style.css) / [publication-modes.css](../../site/css/publication-modes.css)）、实体视觉组件、页面模态布局与 Modern Web 交互标准
- **关联文档**：[总纲 README](./README.md) · [02 信息架构](./02-information-architecture.md) · [原型决策参考](../../site/prototypes/README.md)

---

## 一、核心视觉哲学：同一本数字专刊内的五种「阅读模态」

### 1.1 拒绝两种极端
- **拒绝“同质化 SaaS 模板感”**：长篇指南（深度连续阅读）、真实案例库（严肃档案核验）、技能库（高频检索拿取）与 Default 自检（对照互动图解）承担不同认知任务，不能共用一模一样的渐变 Hero 和同款大圆角卡片。
- **拒绝“分裂式局部样式漂移”**：此前 `default-check.html` 内联了 `.dc-card-*`，`methodology.html` 内联了 `.m-card-*`，`guide-concept.html` 实验了 Risograph 朱红/钴蓝双色。若各模块各自定义视觉系统，全站会分裂为互不隶属的子站。

> **核心原则**：用 **Layer 1 不可动摇母品牌系统 + Layer 2 跨模块共享实体语汇 + Layer 3 四个受控客制化旋钮**，让全站呈现为同一部《负责任与安全使用 AI》数字出版物的不同栏目。

---

## 二、Layer 1 · 全站不可动摇层（Core Brand Invariants）

以下四项为全站硬性约束，任何页面级样式或模态不得违背：

1. **统一外壳与导航锚点**
   - 桌面顶栏（`h-16 sm:h-20`、`nav-glass`）、移动端吸顶子导航（`#site-mobile-nav`）、全站页脚（`#site-footer`）、双语切换（`#lang-toggle`）与深浅色切换（`#theme-toggle`）由 [site/js/layout.js](../../site/js/layout.js) 统一托管。
2. **单一品牌主交互色（否定分立品牌色）**
   - 品牌紫 `--primary: #5e40e0`（深色 `--primary-container: #c3b8ff`）是全站唯一主交互色（对齐 `putongren.org`），用于导航激活、当前 Tab 下划线、主行动按钮与选中态。
   - **明确决定**：不采用 `guide-concept.html` 中的 Risograph 朱红/钴蓝双专色体系替代品牌紫。
   - `.hand-drawn-underline` 仅用于整页最核心的一级观点标题，严禁机械铺满每个标题。
3. **单一全站画布（Atomic Canvas Decision）**
   - 严禁出现“指南页用暖纸、案例库用冷灰、技能库用纯白”的混搭。整站只允许生效同一套全局画布变量，色值以 [publication-modes.css](../../site/css/publication-modes.css) 为唯一标准：
     - **现行冷灰基线 (`data-canvas="cool"`)**：浅色 `#f7f9fc` / 深色 `#0d1117`；
     - **v3.1 推荐出版纸感画布 (`data-canvas="warm"`)**：浅色 `#f9f8f6` / 深色 `#111317`。
   - 从 `cool` 切换到 `warm` 属于**Phase 1A 一次性整站原子切换**（更新 `:root` 与 `.dark` 变量），不允许按页面单独切换。
4. **系统优先字体栈与无障碍硬底线**
   - **字体栈（不依赖大陆易阻塞的大体积外部字体包）**：正文、界面与标题优先走零阻塞本地系统无衬线栈（`'Plus Jakarta Sans', 'PingFang SC', 'Noto Sans SC', 'Microsoft YaHei', system-ui, -apple-system, sans-serif`）；刊头拉引引言仅利用本地系统衬线（`'Songti SC', 'STSong', Georgia, 'Times New Roman', serif`），**禁止**强行外链加载 `Noto Serif SC` 等大体积 CJK Webfont；案号、日期、标准号与 CLI 命令强制使用系统等宽字体（`ui-monospace, 'SFMono-Regular', Menlo, Monaco, Consolas, monospace`）。
   - **无障碍硬约束**：`2px` `:focus-visible` 焦点环、交互控件最小 `44×44px` 触控热区（Phase 1A 须将 `default-check.html` 与 `methodology.html` 内 `40px`/`36px` 按钮统一提升至 `44px`）、禁止仅靠颜色区分状态（WCAG 1.4.1）。

---

## 三、Layer 2 · 跨模块共享实体语汇与统一表面令牌

### 3.1 五类高频实体视觉语法（已起草于 [publication-modes.css](../../site/css/publication-modes.css)，待 Phase 1A 接入全站）
> 注意：当前 `publication-modes.css` 仅被原型文件引用，Phase 1A 合并时将 `[data-mode]` 挂载点统一标准化为 `<body data-mode="...">` 并同步修订 CSS 选择器。

| 实体类名 | 对应对象 | 视觉特征 | 跨页统一行为 |
| :--- | :--- | :--- | :--- |
| `.entity-skill` | `items.json` 中的开源技能（当前 44 项） | 全圆角胶囊（`9999px`）、前置实测状态圆点（🟢即用 / 🟡需配置）、紧凑加粗名称 | 在 `editorial` 点击展开完整 `<dialog>`（桌面端可选联动边注） |
| `.entity-incident` | `incidents.json` 中的实案（当前基线 32 起） | 低圆角档案标牌（`0.45rem`）、左侧立场色点（玫瑰红=违规受罚 / 靛蓝=权益受损）、等宽案号/日期 | 点击弹出案卷详情 `<dialog>`；在 `catalog` 反链为「关联 N 起判例」 |
| `.entity-redline` | 不可技术化委托的硬停机边界（如 4 起使用方零技能案） | 高对比玫瑰红微底框 + 明确 `⛔ 硬停机 / 0 Skill` 标记 | 在 `dossier` 与 `interactive` 强制与 `.entity-skill` 分区隔离呈现 |
| `.entity-dimension` | 四大实务追问 (`Q1`–`Q4`) | 极轻中性描边标签 + 维度编号 | 贯穿章节、案例与技能库筛选的统一分类键 |
| `.entity-citation` | 案号、法规与实证研究引用 | 等宽小字号 + 外部可核验标记 | 明确区隔“生效裁判 / 在案通报 / 技术合规映射声明” |

### 3.2 语义表面令牌收敛（Phase 1A 必做清理）
目前 `site/default-check.html` 内联了 `.dc-card-{amber,indigo,rose,emerald,blue,slate}`，`site/methodology.html` 内联了 `.m-card-{indigo,emerald,amber,rose,slate}`。Phase 1A 合并后统一收口为 Layer 2 全局语义表面类 `.pub-sem-surface--{variant}`（由 [publication-modes.css](../../site/css/publication-modes.css) / [style.css](../../site/css/style.css) 中的 `--pub-sem-*` 变量统一管理亮色与 `.dark` 对比度），删除页面内联重复定义，同时清理旧版重复的弹窗/胶囊样式。

### 3.3 统一详情查看协议（Native `<dialog>` 为主 + 边注可选增强）
- **全端统一基准交互**：完整技能安装命令、网页版平替做法、局限性声明、案卷经过与一手来源链接，全端统一通过原生 `<dialog closedby="any">`（`.pub-dialog`）打开，确保桌面、平板与移动端体验一致无断层。
- **可选渐进增强（P2，Phase 3 决定）**：在 `editorial` 桌面超宽屏（`>= 1280px`）中，可按需挂载右侧边注槽（Sidenote Rail）呈现轻预览，但不得依赖它作为唯一详情通道。

---

## 四、Layer 3 · 四个受控旋钮 × 五种页面阅读模态

在严格锁定 Layer 1 与 Layer 2 后，每个页面通过 `<body data-mode="...">` 仅调节 **4 个受控旋钮**（同时控制单屏认知负荷）：

| 旋钮 | `editorial`<br>(`index.html`) | `interactive`<br>(`default-check.html`) | `dossier`<br>(`incidents.html`) | `catalog`<br>(`library.html`) | `audit`<br>(`methodology.html` / 评测页) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. 网格与留白** | `220px` TOC + `65–68ch` 窄栏正文（可选右栏边注）；高留白 | 单行任务 Tabs + **首屏黄金三段**（默认显影 → 3 秒自测 → 分野底栏），明细与照妖镜放入 `<details>` 折叠 | 紧缩档案头 + **两段分区条（致责/受损）+ 独立红线胶囊** + 紧凑卷宗列表 | 宽屏筛选栏 + 3 栏实用工具卡片栅格 | 分步方法卡 + 响应式决策溯源/评测矩阵表 |
| **2. 容器材质与圆角** | **正文去卡片化**，靠留白与 `1px` 细分割线组织章节；允许破栏大框 | `.pub-sem-surface--*` 语义色块区分「心理/产品默认/滑坡/红线」 | **低圆角档案感**（`0.5rem`），左侧 `3px` 立场色带替代阴影 | **可拿取的工具卡**（`1rem` 圆角），悬停轻抬升与一键复制区 | 容器化响应式数据表 + 日期快照印章感 |
| **3. 字体角色重心** | 系统衬线大标题/拉引引言 + 清晰无衬线正文 | 清晰无衬线引导语 + 对话气泡高亮破绽词句 | 无衬线标题 + **高频等宽案号/日期/效力等级** | 无衬线标题 + **高频等宽 CLI 命令与标准号** | 等宽论文编号/日期快照 + 三档客观评级徽章 |
| **4. 辅助语义色预算** | 极克制（仅破栏提示或红线框出现警示色） | 蓝（产品默认）× 琥珀（滑坡/减速带）× 玫瑰红（硬停机）× 翠绿（稳态） | 玫瑰红（违规致责）× 靛蓝（权益受损）× 红线角标 | 翠绿/琥珀（实测运行状态点） | 绿（默认保护）× 黄（有摩擦）× 红（实测偏移） |

---

## 五、Modern Web 标准与交互契约（强制遵循）

所有前端页面与组件改造必须严格执行原生现代 Web 标准，禁止引入阻塞性 Polyfill 或过时 Hack：

1. **模态框（Modal Dialogs）**
   - 必须使用原生 `<dialog closedby="any">` 配合 `dialog.showModal()`，并提供显式关闭按钮及 `aria-labelledby`。
   - 为兼容尚不支持 `closedby` 属性的浏览器（如 Safari），必须保留 `if (!('closedBy' in HTMLDialogElement.prototype))` 的点击坐标边界判断降级脚本。
   - 底层防滚动穿透必须使用纯 CSS：`dialog:modal { overscroll-behavior: contain; }` 与 `dialog::backdrop { overflow: hidden; overscroll-behavior: contain; }`。**严禁**向 `<html>` 或 `<body>` 写入 `overflow: hidden` 或 `position: fixed`（会引发滚动条消失跳变并破坏 `sticky` 导航）。**注意**：现网 `guide.js`、`library.js` 与 `incidents.js` 三个脚本均仍存在写入 `body` overflow 的遗留代码，须在 Phase 1–2 迁移至原生 `<dialog>` 时一并全量清除。
2. **标签页（Tabs）**
   - `role="tablist"` 必须保持单行横向滚动（`display: flex; overflow-x: auto; scroll-snap-type: inline proximity`），禁止折行。
   - 选中状态严格绑定 `[aria-selected="true"]`，使用 `border-block-end` 伪元素下划线指示，不得仅靠颜色区分或改变字重/内边距引发抖动。
   - 隐藏面板必须使用 `hidden="until-found"` 并监听 `beforematch` 同步激活态，以便浏览器原生 `Cmd+F` 页内查找可直接命中折叠内容；同时 padding/border/背景必须放在 `[role="tabpanel"]` 的内部包裹层上，防止隐藏面板渲染空白条带。
3. **响应式数据表（Data Tables）**
   - 表格容器包裹于 `<div tabindex="0" role="region" aria-labelledby="..." class="table-wrapper">` 中，设置 `container-type: inline-size`。
   - 桌面端使用 `position: sticky` 锁定表头与首列；窄容器下通过 `@container (width < 700px)` 自动折叠为堆叠卡片，隐藏 `thead` 并通过 CSS 变量在 `::before` 注入列标题。
4. **安全与零构建依赖纪律**
   - 保留原生 Vanilla JS（无外部前端框架运行时依赖），所有来自 JSON 的动态文本插值必须经过 HTML 转义（`esc()`）后方可进入 `innerHTML`。
