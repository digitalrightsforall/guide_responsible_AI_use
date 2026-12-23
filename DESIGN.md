---
version: "2.0"
name: "人机分寸指北 · A Field Guide to Safe and Responsible AI Use"
tagline: "善用 AI，知止有度。"
colors:
  primary: "#174E42"
  primaryHover: "#266858"
  primaryShadow: "#0A382E"
  accent: "#E76832"
  accentInk: "#9C491E"
  focusRing: "#AC471B"
  ink: "#113E34"
  inkSecondary: "#143F37"
  inkBody: "#364E47"
  inkMuted: "#506C60"
  paper: "#FBFAF3"
  paperWarm: "#FAF9F3"
  surfaceHero: "#F8F4E7"
  surfaceSubtle: "#F4EEDB"
  surfacePanel: "#F2F1E4"
  surfaceCard: "#FFFEF9"
  surfaceHover: "#EEF3E7"
  border: "#D4DBCD"
  borderControl: "#A8BCAF"
  semantic:
    goBg: "#E4F1E5"
    goInk: "#216343"
    checkBg: "#FCF0D5"
    checkInk: "#80500A"
    stopBg: "#FFE8DD"
    stopInk: "#A53820"
    stopExtremeBar: "#8D331E"
    doBar: "#1E5548"
    platformBg: "#E6EDF0"
    platformInk: "#355565"
    evidenceBg: "#EDF3F5"
    evidenceInk: "#214B5B"
    mechanismBg: "#F4F6EF"
    mechanismInk: "#23485C"
typography:
  fontFamily:
    serif: '"Songti SC", "STSong", "Noto Serif CJK SC", serif'
    sans: '"PingFang SC", "Microsoft YaHei", sans-serif'
    mono: 'ui-monospace, SFMono-Regular, Menlo, monospace'
  scale:
    heroH1: "clamp(28px, 3.65vw, 54px)"
    pageH1: "clamp(30px, 3vw, 45px)"
    h2: "clamp(23px, 2vw, 29px)"
    h3: "20px"
    body: "18px"
    bodyChapter: "17px"
    label: "14px"
    caption: "14px"
  lineHeight:
    heading: "1.32"
    body: "1.75-1.95"
    ui: "1.5"
layout:
  containers:
    wide: "min(85%, 1220px)"
    evidence: "min(90%, 1120px)"
    benchmarks: "min(91%, 1080px)"
    prose: "min(90%, 810px)"
  breakpoints:
    wide: "1200px"
    tabletNav: "1040px"
    tablet: "970px"
    sidebarCollapse: "850px"
    mobile: "760px"
    narrow: "460px"
    compact: "365px"
elevation:
  ctaBase: "0 3px 0 #0a382e, 0 8px 16px #143f3710"
  ctaHover: "0 4px 0 #0a382e, 0 9px 22px #143f3724"
  cardHover: "0 10px 24px #12352c10"
  scenarioHover: "0 7px 15px #173d3314"
  dropdown: "0 12px 28px #153d3324"
  recoveryTarget: "0 0 0 3px #ecc299"
  stickyZ: "2-3"
shapes:
  radiusSm: "6px"
  radiusMd: "8px-10px"
  radiusLg: "12px-16px"
  radiusPill: "30px / 99px"
  radiusCircle: "50%"
  accentLeftBorder: "3px-5px solid"
---

# 人机分寸指北 · DESIGN.md

**A Field Guide to Safe and Responsible AI Use**　｜　Design System Baseline v2.0

> **指北针告诉你方向，走哪条路依然由你决定。**

---

## Overview

本项目采用**温暖纸感出版物 × 实用现场手册（Print Editorial Manual）**视觉语言：以米白纸面为底，深林绿作结构与主要行动色，暖橙作路线与边界提示。读者从不同入口进入同一套页面，色彩、字体、导航、状态提示与翻页机制保持统一，插画随阅读任务变化。

- **品牌与识别**：中文品牌名「人机分寸指北」，英文全称 `A Field Guide to Safe and Responsible AI Use`，主标语「安全、负责任地使用 AI。」与页脚副标「善用 AI，知止有度。」。标志为橙针深绿字标的指北针（`#E96730` / `#C54B22`），与社区外链「普通人的数字权利 (`putongren.org`)」由 [`guide/src/brand.py`](guide/src/brand.py) 与 [`guide/assets/brand.css`](guide/assets/brand.css) 维护。
- **三条阅读路径**：
  1. **按章节顺序读**：[第一章 · 信息的分寸（数据与隐私）](https://rai.putongren.org/chapters/privacy/) → 风险小节 → 章末练习 → [第二章 · 信任的分寸（互动与影响）](https://rai.putongren.org/chapters/judgment/) → [第三章 · 授权的分寸（委托与控制）](https://rai.putongren.org/chapters/control/)。顶部菜单另设「全书目录」直达全书结构。
  2. **手上有件事（按场景探索）**：[生活场景入口](https://rai.putongren.org/scenarios/) → 选择日常活动 → 回答一个具体问题 → 查看「继续 / 核验 / 限制 / 停止」行动页（两次选择直达结果，无需上传文件或填写隐私）。
  3. **已经有担心（按风险探索）**：[风险排查](https://rai.putongren.org/explore/) → 按担心症状筛选 → 专题摘要；熟悉主题的读者可直达[风险图谱](https://rai.putongren.org/risks/)。
- **插画创作准则**：
  - 首页用静态跨页手册（[`manual.svg`](guide/assets/art/manual.svg)）交代核心取舍，场景页聚焦**作出决定之前的一刻**（先画清一个人、一件事、一个选择），机制图指明可干预环节。
  - 图中保留暂停、改选或退出的余地；拿掉插图正文仍成立，拿掉正文插图不得暗示“系统已经保护你”或“照做就绝对安全”。

---

## Colors

### 核心品牌、纸张与文字色

| 语义角色 | Hex 色值 | 用途与规则 |
| :--- | :--- | :--- |
| **Paper / Canvas** | `#FBFAF3` / `#FAF9F3` | 全站背景底色（暖白纸张质感，避免纯白刺眼） |
| **Hero / Surface Subtle** | `#F8F4E7` / `#F4EEDB` | 首屏英雄区底色、章节路线概览区底色 |
| **Panel / Card Surface** | `#F2F1E4` / `#FFFEF9` | 测评工作台底色、卡片与证据条目底色（悬浮 `#EEF3E7` / `#F1F4E8`） |
| **Ink Primary** | `#113E34` / `#143F37` | 标题、品牌字标、高权重正文与摘要标题 |
| **Ink Body & Muted** | `#364E47` / `#506C60` | 长文段落、说明文字、次级标签与页脚文字 |
| **Brand Primary Action** | `#174E42`（悬浮 `#266858`） | 主按钮 `.cta`、选中状态、主要步骤强调（每视区突出一个） |
| **Brand Accent & Signal** | `#E76832` / `#9C491E` | 主标题局部高亮、路线装饰线、章号节点；**小字与图标文字必须用深橙 `#9C491E` 保证对比度** |
| **Focus Ring** | `#AC471B` | 全局 `:focus-visible` 键盘焦点外轮廓（`3px solid`） |
| **Borders & Dividers** | `#D4DBCD` / `#A8BCAF` | 卡片描边、表单控件边框、分节水平分割线 |

### 语义判断框与风险等级色

| 状态 / 类别 | 背景色 | 文字 / 强调边框色 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **继续 (`.go`)** | `#E4F1E5` | `#216343` | 可逆的小步骤，正文明确写出允许继续的条件 |
| **核验 / 限制 (`.check` / `.limit`)** | `#FCF0D5` | `#80500A` | 需要核对原文或收窄授权范围的步骤 |
| **停止 (`.stop`)** | `#FFE8DD` | `#A53820` | 不可逆风险与紧急红线，配 `⊘` 前缀与现实求助动作 |
| **极高风险行动带 (`.summary[data-level="极高"] .do`)** | `#8D331E` | `#FFFFFF` | 风险摘要卡片底部全宽行动条（常态行动条为 `#1E5548`） |
| **平台责任 (`.platform`)** | `#E6EDF0` | `#355565` | 独立说明平台义务与法律边界，避免将结构性成本推给个人 |
| **机制示意图 (`.mechanism`)** | `#F4F6EF` | `#23485C` / `#8B411C` | 细格线图解背景配深蓝灰连线与暖棕人工确认标签 |
| **严重度文字 (`.sev极高` / `.sev高` / `.sev中`)** | — | `#AC421B` / `#896012` | 风险摘要卡片内文字等级标记（不合并为单一数值分） |

### 列表条目徽章与首页卡片色调

- **条目类型徽章（`guide.css`）**：
  - `风险`：浅杏 `#F7E5D5` / 深棕 `#8C401C`（极高风险 `#F3DCD3` / `#852E1B`；中风险 `#E1EBE5` / `#285448`）
  - `证据`：浅蓝灰 `#EDF3F5` / 深青灰 `#214B5B`（徽章 `#275667` 白字）
  - `练习 / 解析 / 行动`：浅麦黄 `#FFFBEF` / 边框 `#DFC9A2`（徽章 `#F6DFAC` / `#6E4017`）
  - `导读`：浅青绿 `#EAF1E3`（徽章 `#184F43` 白字）
  - `测评`：浅蓝灰徽章 `#E4EBF0` / `#285365`
  - `反馈`：透明底虚线框（不抢正文阅读层级）
- **首页入口卡片底色（`home.css` + `field.css`）**：按场景探索 `#FBF2DE`、按风险探索 `#EAF2E9`；三章卡片依次为 `#F9EBCC`、`#F8E6C7`、`#E5EEE3`。

---

## Typography

| 层级 | 字体栈 | 字号（桌面 → 移动） | 行高与字重 |
| :--- | :--- | :--- | :--- |
| **首页主标题 (`.home .hero h1`)** | `"Songti SC", "STSong", "Noto Serif CJK SC", serif` | `clamp(28px, 3.65vw, 54px)` → `min(8vw, 48px)` | `1.27` · `font-weight: 900` · 紧凑字距 `-0.045em` |
| **内页一级标题 (`.inner h1`)** | 宋体衬线栈 | `clamp(30px, 3vw, 45px)` | `1.32` · `900` · `text-wrap: pretty` |
| **二级标题 (`h2`)** | 宋体衬线栈 | `clamp(23px, 2vw, 29px)` | `1.32` · `900` · `text-wrap: pretty` |
| **导读节点标题 (`.beat h3`)** | 宋体衬线栈 | `clamp(21px, 2vw, 26px)` | `1.4` |
| **正文（风险页 / 导读节）** | `"PingFang SC", "Microsoft YaHei", sans-serif` | `18px`（导读 `.beat p` `17px` → 移动 `16px`） | `1.75–1.95` |
| **来源、徽章与元数据 (`.cite`, `.label`, `.ev-kind`)** | 无衬线栈 | `14px`（来源说明不小于 `14px`） | `1.65–1.75` |
| **命令与代码 (`code`)** | `ui-monospace, SFMono-Regular, Menlo, monospace` | `0.94em`（引用块内 `14px`） | `overflow-wrap: anywhere` |
| **数据与表格 (`table`, `.nav b`)** | 无衬线栈 | `15px–18px` | `font-variant-numeric: tabular-nums` 等宽数字对齐 |

---

## Layout

### 样式表层叠顺序（由 [`guide/src/layout.py`](guide/src/layout.py) 控制）

全站 HTML 按固定顺序加载样式文件，后加载层只做版式覆盖与增强，不重复定义底层基础元素：

1. `style.css`（全局基线、版心、卡片、语义框、表单）
2. `home.css`（仅首页 `index.html` 加载：Hero 背景渐变与首屏双入口）
3. `field.css`（跨页手册 Cover、对话气泡、情景卡片、机制网格与响应式收拢）
4. `guide.css`（章节时间轴 `.beat`、导读路线图、清单与 `/benchmarks/` 矩阵交互）
5. `edition.css`（证据库双栏检索、`recovery` 应急编号卡、测评比例条与打印样式）
6. `brand.css`（品牌字标尺寸、主标语、社区页脚与箴言引用块）

### 容器宽度与响应式断点

- **四级内容容器**：
  - 全站页眉、页脚、首页与场景网格：`.wrap` / `.inner:has(.scenarios)` 宽 `min(85%, 1220px)`
  - 证据库（`/evidence/`）：`.inner` 宽 `min(90%, 1120px)`（`215px` 吸顶左栏 + `44px` 间距 + 主内容区）
  - 测评对照工作台（`/benchmarks/`）：`.inner` 宽 `min(91%, 1080px)`
  - 长篇导读、风险正文与说明页：`.inner` 宽 `min(90%, 810px)`（保证每行中文阅读字符数克制，不铺满超宽屏）
- **关键断点行为**：
  - `<= 1200px` / `<= 1040px`：导航间距压缩，桌面容器放宽至 `90%–94%`。
  - `<= 850px`：页眉资源链接收拢进 `<details class="mobile-links">` 下拉菜单；`/evidence/` 侧栏改为上方横排换行按钮；页脚由 4 列转为 3 列网格。
  - `<= 760px`：首页 Hero 改为纵向先文后图；`.decision` 头部改为图文上下倒序叠加；卡片网格转为单列；场景列表转为左缩略图（`27%` / `max-width: 105px`）+ 右文案横排卡；机制图通道从水平三列变为垂直箭头流。
- **独立网址与打印**：所有章节、题目、行动页、风险页与独立证据页均输出独立目录路径（如 `/scenarios/upload/`、`/risks/control/permissions/evidence/`）；`/chapters/review/`（`data-page="finish"`）配置 `@media print` 仅打印便携五条提醒卡，隐藏页眉页脚与按钮。

---

## Elevation & Depth

本设计系统采用**低海拔、以 1px 线框为主的印刷分层**，仅在交互焦点和吸顶表头处使用克制阴影：

- **默认态无模糊大投影**：普通卡片、行列表与摘要框依赖 `1px solid #d4dbcd` 边框与底色反差建立层次。
- **主按钮物理厚度（`.cta`）**：`0 3px 0 #0a382e, 0 8px 16px #143f3710`，悬停轻微上浮 `translateY(-2px)` 并过渡 `200ms`。
- **卡片悬停浮动**：首页卡片悬停上浮 `translateY(-4px)` 配 `0 10px 24px #12352c10`；场景卡悬停上浮 `translateY(-3px)` 配 `0 7px 15px #173d3314`。
- **浮层与锚点高亮**：小屏资源下拉菜单 `.mobile-links div` 使用 `0 12px 28px #153d3324`；应急卡 `:target` 高亮使用 `0 0 0 3px #ecc299` 外光环；参考文献锚点 `[id^=ref-]:target` 使用暖黄高亮 `#fff2ce`。
- **表格吸顶层级**：`/benchmarks/` 与测评矩阵表头 `thead` 为 `z-index: 2–3`，首列 `th:first-child` 水平滚动吸顶配 `1px 0 #ccd9d1` 右分界线。
- **动效纪律**：悬停过渡保持 `150–220ms`；全局强制遵循 `@media (prefers-reduced-motion: reduce)`，关闭一切位移与平滑滚动。

---

## Shapes

- **圆角尺度**：
  - 徽章与代码标签：`4px–6px`（内部列表标签 `5px`，机制节点 `6px`，`.prompt-box` / `.beat-move` `6px`）
  - 按钮、输入框、表单与卡片：`8px–10px`（主按钮 `.cta` `9px`，普通列表行 `.row` 与 `.watch-card` `10px`）
  - 大型卡片与面板：`12px–16px`（情景卡片 `.scenarios .card` `14px`，风险摘要 `.summary` `14px–16px`，测评工作台 `.toolshelf` `16px`）
  - 胶囊与圆形元素：`30px / 99px`（搜索框 `.search` `24px`，标签页 `.tabs` `30px`，防御类型胶囊 `.def-badge` 与 `.ev-kind` `99px`，箭头圆钮 `50%`）
- **边框语法**：
  - 常规容器为 `1px solid`。
  - 反馈入口（`.type-反馈`）与可打印口袋卡（`.pocket`）采用 `dashed` 虚线区分辅助状态。
  - **语义左边框（`3px–5px solid`）**：用于动作提示框（`5px`）、导读行动提示 `.beat-move`（`3px solid #24604b`）、实证解决条目 `.sol-item`（`3px solid #174e42`）、提示箴言 `.principle`（`4px solid #dc6637`）与重点证据靶向 `.ev-entry:target`（`4px solid #9c491e`）。

---

## Components

### 1. 页眉导航、搜索与移动端资源抽屉
- **结构**：左侧指北针 + 站名（`80px` 高度）+ 三大主阅读入口（全书目录、生活场景、风险图谱）+ 细竖线分隔的工具资料组（产品检查、测评对照、证据库）+ 右侧胶囊搜索入口。
- **状态指示**：当前页面以底部实线 `.on`（`2px #e57642`）+ `aria-current="page"` / `location` 标识；`<= 850px` 时右侧资源组收入 `<details class="mobile-links">`，内含当前项时自动橙色加粗汇总按钮。

### 2. 首页 Hero 与双路径入口卡
- **Hero 区**：左栏展示英文副题、带橙色句点的高大宋体主标题、3 行日常提问、主 CTA（`从第一章开始读 →`）与下划线次入口（`全书目录 →`）；右栏放置静态跨页手册 [`manual.svg`](guide/assets/art/manual.svg)（带 `-3deg` 微倾出版感）。
- **下方卡片区**：「从你的问题出发」并列两张大路由卡（按场景 / 按风险），随后「全书三章」三栏卡片底部叠加三幅连续风景插画与章节标签。

### 3. 场景决策页与两步行动页
- **问题页**：`.decision` 网格左题右图（`1.45fr 1fr`），下方直列选项 `.row`，无需填写或上传真实资料。
- **行动页**：顶部单卡明示「继续 / 核验 / 限制 / 停止」结论框，随后分列「接下来怎么做 / 停下后怎么做」、紧急停止提醒（如有）、蓝灰「平台也有责任」模块、对应工具检查链接及「← 换一个回答 / 查看其他场景 →」出口。

### 4. 风险摘要卡（`.summary`）与独立证据页
风险页标题下直接呈现 `.summary` 卡片（摘要前不放大幅插图）。以[邮箱与网盘授权范围](https://rai.putongren.org/risks/control/permissions/)为例，下列文字演示各字段的职责：

| 字段位置 | 示例内容（来自 `guide/src/knowledge.py` `permissions`） |
| :--- | :--- |
| 卡片头部 `.sum-head` | `适用情境` 标签 + 防御类型胶囊 `.def-badge`（如「操作与边界控制」） |
| 风险是什么 | `只想整理一张表格，授权窗口却可能要求读取整个网盘。超出任务范围的共享文件也可能被助手访问。` |
| `.facts` 左列 `风险等级` | `高`（等级与可控性桌面端并排，仅说明紧迫度与后果） |
| `.facts` 右列 `能否彻底解决` | `可限制或撤销后续访问。已经读取、缓存的副本需要另行处理。` |
| `.do` 底部全宽色带 | `先做什么：只给任务所需的读权限。授权框没有明确限定到选中的文件或文件夹，就取消连接，改用获准分享的必要文字。` |

紧接摘要后放置机制说明（及适用于 `memory`/`retention`/`workflow`/`permissions` 的 `.mechanism` 结构图）、风险实证、可比实验矩阵（若有）、拆分后的「实证有效做法 vs. 民间智慧」、平台责任与独立证据页（`/evidence/` 子页）入口。

### 5. 导读节（`.beat`）、行动提示与章节回顾
- **阅读节奏**：每章顶部放置 `.overview` 路线卡片（含小人插画 `step-1..3.svg` 与快速锚点 `.jump`）；正文由左侧垂直时间轴与橙点标识的 `.beat` 节组成，每节内嵌绿色左边框 `.beat-move` 操作建议及对应风险深链；章末提供 `.takeaway` 小结、`.read-progress` 原生进度条与带目标标题的 `.flip` 翻页导航。

### 6. 机制示意图（`.mechanism`）
由 [`guide/src/plates.py`](guide/src/plates.py) 与 CSS 网格实现的可换行文本结构图（不把大量汉字烘焙进位图）。实线连线表示直接路径，虚线连线表示条件路径（`.conditional`），暖棕文本标注人工介入或确认点，图例与同义文字紧随其后。

### 7. 测评对照视图与交互矩阵（`/benchmarks/`）
- **结构**：顶部工具架 `.toolshelf` 支持选择研究主题、添加对比模型、应用预设组合与展开指标勾选项；下方 `#matrix` 表格支持吸顶首列、比例型数值条（`td.ratio` 渐变进度条）、无结果占位于灰色显示（`.no-result` 展示 `—`）与浏览器本地 Canvas PNG 导出（无数据上传）。

### 8. 全站证据库（`/evidence/`）与本地核查清单（`.checklist`）
- **证据库**：左侧 `215px` 吸顶分类筛选（同行评审、预印本、法规标准、法院裁判、厂商文档、媒体报道），右侧检索栏与可折叠 AI 初稿摘要（`.brief`，显式标明供快速扫读、需对照原件），每条保留站内反向引用链接。
- **工具清单**：使用原生复选框（`accent-color: #185143`），选中后底色转为 `#e7efe3`，并明示“勾选只留在本机页面、不上传、不作为安全证明”。

---

## Do's and Don'ts

### Do（必须遵守）
- **Do · 保持无障碍基线**：正文对比度至少 `4.5∶1`，大字与关键图形至少 `3∶1`；导航、面包屑、折叠按钮与页脚链接触控高度达到 `44px`；所有键盘焦点保留 `3px solid #ac471b` 轮廓；关闭图片或仅用键盘仍能完成导航、查证与复制链接；宽表放在 `.tbl-wrap` / `.matrix-scroll` 内部横向滚动，绝不引起整页横向漂移。
- **Do · 清晰分离三种评估维度**：风险等级、个人可控性、证据强度在卡片和正文中必须分字段呈现；研究数据标明模型版本、任务条件、分母与数值方向；无可比数据时直说缺口。
- **Do · 紧急场景行动前置**：涉及急症、心理危机、人身危险或涉密材料时，将 `.stop` 停下提示与现实求助模板放在页面最前方，收起会延误行动的练习与工具推荐。
- **Do · 源码单一修改原则**：所有样式、文案与数据均在 `guide/src/`、`guide/assets/` 或 `guide/data/` 中编辑，再通过 `npm run build` 编译生成 `site/`。

### Don't（严禁事项）
- **Don't · 不要把不同来源混为一谈**：不得把待决诉讼主张写成既定事实，不得把民间经验或博客建议包装成对照干预实证，不得把未测项目用 `0` 或平均分填补进测评矩阵。
- **Don't · 不要跨研究强行合成单一“安全总分”**：`/benchmarks/` 中的比例条仅编码单个指标的大小，不得用来把多项异构研究平均成品牌排行榜。
- **Don't · 不要在装饰图中烘焙可读文字**：需要随字号缩放或复制的说明文字、对话与金额一律保留为真实 HTML 文本，插画仅做示意并配准确 `alt` 属性（装饰性图片使用空 `alt=""`）。
- **Don't · 不要直接修改 `site/` 下的生成文件**：下次运行构建脚本会彻底清空并重建 `site/`。

---

## Implementation & Source Map

当前指南源码位于 [`guide/`](guide/)，编译产物输出至根目录 `site/`（已纳入 `.gitignore`，由 Vercel 与 GitHub Pages 在部署时自动执行 `npm run build` 生成，线上站点：[rai.putongren.org](https://rai.putongren.org/)）。

| 维护工作 | 对应源文件 |
| :--- | :--- |
| 品牌识别、站名、指北针 SVG | [`guide/src/brand.py`](guide/src/brand.py) · [`guide/assets/brand.css`](guide/assets/brand.css) |
| 首页与章节结构、面包屑与页脚 | [`guide/src/reading.py`](guide/src/reading.py) · [`guide/src/layout.py`](guide/src/layout.py) · [`guide/src/stream_guides.py`](guide/src/stream_guides.py) |
| 场景、练习、应急卡与工具清单 | [`guide/src/content.py`](guide/src/content.py) · [`guide/src/practice.py`](guide/src/practice.py) · [`guide/src/build.py`](guide/src/build.py) · [`guide/data/default-watch.json`](guide/data/default-watch.json) |
| 风险正文、出处元数据与证据库 | [`guide/src/knowledge.py`](guide/src/knowledge.py) · [`guide/src/evidence_meta.py`](guide/src/evidence_meta.py) · [`guide/src/evidence_lib.py`](guide/src/evidence_lib.py) |
| 测评矩阵卡片与前端导出交互 | [`guide/src/benchmarks.py`](guide/src/benchmarks.py) · [`guide/src/routes.py`](guide/src/routes.py) · [`guide/assets/bench.js`](guide/assets/bench.js) |
| 样式层与插画静态资源 | [`guide/assets/`](guide/assets/)（`style.css` / `home.css` / `field.css` / `guide.css` / `edition.css` / `brand.css` / `art/*.svg`） |
| 机制图结构渲染 | [`guide/src/plates.py`](guide/src/plates.py) |

### 插画资产清单

| 层级 | 资产范围 | 说明 |
| :--- | :--- | :--- |
| 首页主视觉 | [`guide/assets/art/manual.svg`](guide/assets/art/manual.svg) | 静态跨页手册插画 |
| 章节与路线图 | `guide/assets/art/chapter-1..3.svg`、`step-1..3.svg` | 营地、岔路、掌舵连续人物插画及阅读路线图 |
| 生活场景与小屏缩略图 | `guide/assets/art/{upload,verify,support,publish,connect,shop}[-small].svg` | 六幅决定前人物插画及小屏物件缩略图 |
| 机制示意图 | [`guide/src/plates.py`](guide/src/plates.py) | 记忆与删除、外部内容与授权两张可重排结构图（内容变动时复核路径和图例） |

### 构建验证与回归检查项

在仓库根目录执行 `npm run build && npm test`（覆盖全部页面可达性、外链一致、测评矩阵与文献双向门禁）。每次视觉或内容改版上线前应逐项复核：

- [ ] 读者能区分顺序阅读、按场景探索和按风险探索；后两条路径均可在两次选择内抵达相应结果。
- [ ] 在 `320`、`390`、`768`、`1024`、`1440 px` 宽度及 `200%` 文字缩放下检查标题、气泡对话、人物、主按钮、风险摘要与宽表。
- [ ] 关闭图片、只用键盘或不辨颜色时，仍可完成导航、判断、查证与复制链接。
- [ ] 直接打开分支结果或独立证据网址，无需前序操作就能理解情境；刷新与返回不丢失当前页面。
- [ ] 风险等级、可控性、首要动作和来源类型清楚分开；未实测项没有伪造分数，民间经验没有被包装成实证。
- [ ] 紧急页先给停止行动与现实求助路径；平台责任不混入要求个人完成的清单。
- [ ] 每幅机制图都能对应正文依据，并标出直接路径、条件路径与人工确认环节。
