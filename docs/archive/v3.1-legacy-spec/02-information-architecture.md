# 02 · 网站信息架构与多页联动策略

- **版本**：`v3.1`
- **日期**：`2026-12-11`
- **状态**：`Active Spec`
- **适用范围**：全站页面边界、统一导航、双向实体深链、中英双语 i18n、SEO 与静态部署
- **关联文档**：[总纲 README](./README.md) · [01 内容策略](./01-content-and-theory-strategy.md) · [03 视觉与交互系统](./03-visual-and-interaction-system.md) · [04 数据契约](./04-data-schema-and-engineering.md)

---

## 一、全站站点地图与五大正式栏目边界

v3.0 目标静态站点（部署于 `https://rai.putongren.org`，目录 `site/`）由 **5 个正式核心页面**（以及规划中的第 6 个独立评测专页）构成，各页面服务于截然不同的认知任务，避免页面职责重叠：

| 页面路径 | 阅读模态 (`data-mode`) | 核心读者问题 | 核心承载内容 |
| :--- | :--- | :--- | :--- |
| **`site/index.html`** | `editorial` | “系统理解普通人如何安全负责任地使用 AI，按我的职业角色该怎么落日常习惯？” | 6 章长篇实务指南（含 4 个默认开关自检、6 大交接时刻工作流、角色阅读路径 Playlists、一页随身卡、右侧边注槽） |
| **`site/default-check.html`** | `interactive` | “我现在正在干这件事，我不知不觉把 AI 当成了什么？有没有在滑坡？” | 30 秒交互自检器（5 大高反差日常任务 Tabs、首屏黄金三段、按需展开对话照妖镜与滑坡明细、减速带 vs 硬停机分野） |
| **`site/incidents.html`** | `dossier` | “真的有人因为这样出事吗？法律和监管机构是怎么判的？” | 中外真实司法判决、行政处罚与安全通报档案（当前基线 **32 起**：18 致责 / 14 受损，两段分区条 + 正交红线角标 + 等宽案号） |
| **`site/library.html`** | `catalog` | “我需要哪个具体防线工具？网页端不用命令行怎么平替？怎么装进 Agent IDE？” | 44 项开源 `SKILL.md` 工具附录（四大追问×四时序筛选、真实客户端适配标签、网页版平替做法、反向关联判例徽章、一键复制命令） |
| **`site/methodology.html`** | `audit` | “这套指南为什么这样设计？背后有哪些实验数据和文献支撑？局限在哪？” | 四步实证构建方法、Tri-System 认知底座、10 组理论→设计决策溯源表、主动承认的局限与边界（面向研究者/社区，置于页脚与尾注） |
| *`site/default-watch.html`（Phase 4 规划）* | `audit` | “豆包、Kimi、DeepSeek、Cursor 这些产品开箱默认安全吗？会诱导我滑坡吗？” | CN-AI Default Watch v1.0 公开体检矩阵（Layer 1 默认开关审计 + Layer 2 中文暗黑模式探针 + Layer 3 Agent 抗劫持） |

> 注：概念原型文件已归口至 [site/prototypes/](../../site/prototypes/README.md)，不再占用 `site/` 根路径。

---

## 二、导航与入口分流策略

### 2.1 统一物理外壳（真单一事实来源 · 4 项精简主导航）
双模型代码审查确认，目前 [site/js/layout.js](../../site/js/layout.js) 与 [scripts/sync-layout.js](../../scripts/sync-layout.js) 各自维护了一份硬编码 HTML 模板与词典且已出现字段漂移。**`Phase 0.5` 必须将其重构为单一共享布局配置/模板模块**，供浏览器端 `layout.js` 与构建脚本 `sync-layout.js` 共用，彻底消除双副本分叉。

目标主导航项收敛为面向普通使用者的 **4 个高频核心入口**（不将研究者向的 `methodology.html` 塞入主导航，改为置于全站页脚 `#site-footer` 及指南/自检页尾部）：
1. **实务指南** (`index.html`)
2. **30 秒自检** (`default-check.html` — 替代偏技术词的“Default 自检”，普通人一眼能懂)
3. **技能库** (`library.html`)
4. **真实案例库** (`incidents.html`)
- 右侧固定外部锚点：`putongren.org 官网 ↗` + 语言切换（`#lang-toggle`）+ 深浅色切换（`#theme-toggle`）+ GitHub 仓库链接。
- **移动端适配硬要求**：`#site-mobile-nav` 必须改为单行横向可滚胶囊条（`display: flex; overflow-x: auto; white-space: nowrap`），防止在 `375px` 屏幕下出现多栏挤压或折行溢位。

### 2.2 首页首屏不堆积交互，改用“精简导流条”
- **禁止**把完整的 5 场景自检大面板硬塞进 `index.html` Hero，避免破坏长篇阅读节奏与首屏 LCP。
- `index.html` 刊头（Masthead）下方提供一行精简快捷任务胶囊（如「写公文/文案」「Agent 编程」「问健康/情绪」「防深伪换脸」），点击直达 `default-check.html#<scenario-id>` 并自动激活对应 Tab；下方另设**角色阅读路径条（Reading Playlists）**引导长文精读。

---

## 三、跨页实体双向深链（Cross-Entity Deep Linking）

全站围绕「技能（`items.json`）」「案卷（`incidents.json`）」「自检场景（`default-scenarios.json`）」与「指南章节（`chapter-1..6.md`）」构建无死角互文网络：

```mermaid
flowchart LR
    Guide["index.html<br/>[skill:id] / [incident:id]"] -->|"桌面优先: 右栏边注预览<br/>深看: 原生 dialog"| Library["library.html#&lt;id&gt;"]
    Guide -->|"点击案号/胶囊"| Incidents["incidents.html#&lt;id&gt;"]
    DefaultCheck["default-check.html#&lt;scenario&gt;"] -->|"点击实案标签 -> dialog"| Incidents
    DefaultCheck -->|"点击技能药丸 -> dialog"| Library
    Incidents -->|"countermeasure_skills 非空"| Library
    Incidents -.->|"countermeasure_skills 为空"| Redline["⛔ 零技能红线警示<br/>(法律/线下核验)"]
    Library -->|"启动时反向聚合 incidents.json<br/>'关联 N 起真实判例'"| Incidents
```

### Hash 路由规范（Zero-Backend Deep Linking 与现状修复）
为保障静态托管环境（GitHub Pages / Vercel / Nginx）直接刷新不报 404，跨页定位统一使用 URL Hash。**`Phase 0.5` 须立即修复现网两处解析断链**（当前 `library.js` 仅识别 `#skill=` 导致 `#feed-to-ai` / `#<id>` 失效，`incidents.js` 仍拼装 `?id=`/`?skill=`）：
- `library.html#<category>` / `library.html#skill=<id>` / `library.html#<id>`（`library.js` 需同时兼容分类 Hash 与直接拉起对应技能弹窗）
- `incidents.html#<incident-id>`（定位高亮并支持对历史 `?id=` 查询参数的向后兼容回落）
- `default-check.html#<scenario-id>`（初始激活对应任务 Tab，如 `#workplace-writing`、`#ambient-deepfake-family`）
- `index.html#<section-anchor>`（章节直达锚点）

---

## 四、务实双语（i18n）与 SEO/域名统一策略

1. **双语状态持久化**：全站统一使用 `localStorage.getItem('rai_lang') || 'zh'`（默认简体中文，一键切换英文 `en`）。**`Phase 0.5` 必须修复 `incidents.js` 误读旧键 `localStorage("lang")` 且调用未定义 `updateLanguageUI()` 导致的切换崩溃**，并清理 `incidents.js` 对不存在字段 `sk.title_en` 的读取。
2. **分层双语策略（解耦并网阻塞）**：
   - **生产核心层（必须保持 100% 中英双语）**：`index.html`（6 章指南）、`library.html`（44 项技能）、`incidents.html`（32 起案例）及 `layout.js` 导航外壳；
   - **本土情境层（允许中文先行并网）**：`default-check.html`（包含大量微信视频、机关红头文件、国内 AI 产品案例）在 Phase 1A 先以高质量中文正式并网，英文模式下提供精简英文导览摘要与引导跳转；`methodology.html` 英文版纳入 Phase 1B，服务国际研究者同行而不阻塞核心上线。
3. **域名与 SEO 历史漂移治理（`Phase 0.5` 必修）**：
   - 代码审查发现 [site/sitemap.xml](../../site/sitemap.xml)、[site/robots.txt](../../site/robots.txt) 及部分 `<link rel="canonical">` 仍指向历史路径 `https://putongren.org/guide_responsible_AI_use/`，且 `sitemap.xml` 漏收 `incidents.html`。
   - `Phase 0.5` 统一将 `canonical`、`sitemap.xml`、`robots.txt` 修正至主域名 `https://rai.putongren.org/` 并补齐全部正式页面。
