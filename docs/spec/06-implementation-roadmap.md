# 06 · 分阶段开发实施路线图与验收门禁

- **版本**：`v3.1`
- **日期**：`2026-12-11`
- **状态**：`Active Spec`
- **适用范围**：将“Default 显影框架 + Publication 三层视觉系统 + CN-AI Default Watch”合并为一条单一、零破坏的演进路线
- **关联文档**：[总纲 README](./README.md) · [02 信息架构](./02-information-architecture.md) · [03 视觉与交互系统](./03-visual-and-interaction-system.md) · [04 数据契约](./04-data-schema-and-engineering.md)

---

## 一、路线图全景与依赖关系

```mermaid
flowchart TD
    P0["Phase 0 (已完成)<br/>多文档 Spec 体系 + 档案归档 + 原型剥离<br/>default-check(v0.2) & methodology 原型就绪"] --> P05["Phase 0.5 (现网止血热修)<br/>修 node --check / verify-guide 空转 / incidents.js 崩溃<br/>清除乱码 + 重编 Tailwind + 单源外壳 + 域名统一"]
    P05 --> P1A["Phase 1A (样式收口与中文先行并网)<br/>4 项顶栏 + 横滚移动导航 + default-check 首屏三段<br/>页脚并入 methodology + verify-scenarios.js"]
    P1A --> P1B["Phase 1B (可选双语摘要补齐)"]
    P1A --> P2["Phase 2 (可与 P3 并行)<br/>incidents(dossier) & library(catalog) 升级<br/>两段分区条 + 独立红线胶囊 + 反向判例关联"]
    P1A --> P3["Phase 3 (可与 P2 并行)<br/>index(editorial) 专刊正文升级<br/>刊头压缩 + 角色阅读路径 + 随身卡 (+ P2 边注槽)"]
    P1A --> P4["Phase 4 (独立子里程碑)<br/>CN-AI Default Watch v1.0 试点<br/>4-6 款大陆产品 D1-D5 + A1-A2 + 10 探针 + 14 天预通知"]
```

---

## 二、各阶段详细交付物与验收门禁

### Phase 0 · 规范确立与仓库整理（✅ 已完成）
- **已完成交付**：
  - 建立 `docs/spec/` 模块化正式规范集（`v3.0` 起草，经双模型交叉评审升级至 `v3.1`）；
  - 将 v1、v2 升级路线及 v2.5 过渡草案归档至 [docs/archive/](../archive/README.md)；
  - 将探索性概念页面移入 [site/prototypes/](../../site/prototypes/README.md) 并修复相对资源路径；
  - 完成 `site/default-check.html`（v0.2）与 `site/methodology.html`（10 组理论映射）独立原型。

---

### Phase 0.5 · 现网基线止血与门禁修复（Hotfix · 动新功能前必做）
- **目标**：先修好地基裂纹——解决双模型评审实证揪出的假绿门禁、线上脚本崩溃、乱码、样式缺类与数据口径矛盾，绝不在带病基线上叠加新特性。
- **核心任务**：
  1. **修复 `npm test` 假绿门禁**：将 `node -c site/js/*.js scripts/*.js` 改为逐文件 `node --check`；重写 [verify-guide.js](../../scripts/verify-guide.js) 真实校验 `makePill()` / `makeIncidentPill()` 与章节锚点；在 [verify-data.js](../../scripts/verify-data.js) 补齐 `manual_alternative_*`、`limitations_*`、`name_zh`、`verification_criterion_*` 校验；将 `validate-incidents.js` 与 `validate-references.js` 并入 `npm test`。
  2. **修复现网运行时 Bug 与深链断裂**：修复 [incidents.js](../../site/js/incidents.js) 误读 `localStorage("lang")`（改为 `rai_lang`）、调用未定义 `updateLanguageUI()` 报错与引用不存在 `sk.title_en` 问题；修复 [library.js](../../site/js/library.js) 使其同时兼容 `#<category>`、`#skill=<id>` 与 `#<id>`，并在 `incidents.js` 统一 Hash 路由。
  3. **清除字符乱码与修复域名/SEO**：清除 `content/guide/zh/chapter-4.md`（7 处）与 `site/incidents.html`（3 处）`U+FFFD` 乱码；将 `sitemap.xml`、`robots.txt` 与 `<link rel="canonical">` 统一至 `https://rai.putongren.org/` 并补录 `incidents.html`；如实更新页脚统计说明（Vercel Web Analytics）。
  4. **修复 Tailwind 扫描范围与过期产物**：收窄 [tailwind.config.js](../../tailwind.config.js) 排除 `site/prototypes/` 与 `site/js/guide-content-cache.js`，将 `build:css` 并入 `npm run build`，立即重编 `site/css/tailwind.css`。
  5. **抽离真单源布局模块**：合并 [layout.js](../../site/js/layout.js) 与 [sync-layout.js](../../scripts/sync-layout.js) 的双副本模板为单一共享配置源，并将 `#site-mobile-nav` 改为单行横向可滚胶囊。
  6. **案例红线数据校准**：核查 `incidents.json` 中青少年危机与纯受害案的 `countermeasure_skills` 口径（清空或拆分供给/受害字段），同时复核 `TC260-005` 标准全称与条文引用。
- **验收门禁**：
  - `npm test` 与 `npm run build` 全量通过（且逐文件检查全部业务 JS 均无语法错误）；
  - 在 `incidents.html` 点击中英切换无控制台 `ReferenceError`；`library.html#feed-to-ai` 与 `library.html#<id>` 均正常生效。

---

### Phase 1A · 样式收口、`default-check` 首屏精简与中文先行并网
- **目标**：消除局部样式令牌漂移，把精简过首屏认知负荷的 `default-check.html` 与 `methodology.html` 接入统一母品牌外壳，正式对外开放。
- **核心任务**：
  1. **全局画布原子拍板**：确认整站保持 `cool`（`#f7f9fc`）还是统一切换为 `warm`（`#f9f8f6` / `#111317`），全站一次性生效，不再使用阻塞大陆首屏的外部 CJK Webfont。
  2. **样式令牌合并与触控修复**：将 [publication-modes.css](../../site/css/publication-modes.css) 的 `.entity-*`、`--pub-sem-*` 及统一 `[data-mode]` 挂载点（`<body data-mode="...">`）并入正式样式；清除 `default-check.html`（`.dc-card-*`）与 `methodology.html`（`.m-card-*`）内联重复样式；将交互按钮最小热区统一提升至 `44×44px`。
  3. **交互减负（首屏黄金三段）与 4 项精简导航**：按 `03` §四调整 `default-check.html`，首屏锁定「默认显影 → 3 秒自测 → 分野底栏」，将冗长滑坡明细与扩展对话切片折叠入 `<details>`；顶栏仅新增「30 秒自检 (`default-check.html`)」（凑齐 4 项主导航），`methodology.html` 置于页脚与尾注入口。
  4. **新增场景门禁**：新增 `scripts/verify-scenarios.js` 校验 `default-scenarios.json` 并接入 `npm test`；更新 `sitemap.xml`。
- **验收门禁**：
  - `npm test`、`npm run build` 退出码 `0`；
  - 全站 5 页顶底栏高度、深浅色与 `375px` 移动端单行导航无溢位；`default-check.html` 在 375px 与 1440px 下无缺失 Tailwind 类错位。

### Phase 1B · 双语摘要与研究者英文对照（不阻塞 Phase 1A）
- **目标**：在不拖慢 Phase 1A 上线的前提下，为 `methodology.html` 补齐英文版本，并为 `default-check.html` 补齐精简英文导览摘要（`default-scenarios.en.json`）。

---

### Phase 2 · 档案库（`dossier`）与技能库（`catalog`）深度联动升级（可与 Phase 3 并行）
- **目标**：打破“三页同构模板感”，实现案例库（当前基线 32 起）与 44 项技能的双向实时互文，消除统计图语义错误与遗留 `body` 锁滚动。
- **核心任务**：
  1. **改造 `site/incidents.html` 与 `site/js/incidents.js`（`dossier` 模态）**：
     - 在紧缩档案头下方渲染基于 `incidents.json` 实时计算的**两段分区分布条**（18 起违规致责 vs 14 起权益受损）**+ 独立正交红线筛选胶囊**（当前基线 4 起使用方零技能红线），点击即可联动筛选；
     - 采用低圆角卷宗行与等宽案号/机构元数据；对使用方零技能案件渲染 `.entity-redline`（「⛔ 零技能映射红线」）。
  2. **改造 `site/library.html` 与 `site/js/library.js`（`catalog` 模态）**：
     - 反向聚合 `incidents.json` 中指向技能的引用，在技能卡露出 `关联 N 起真实判例` 徽章；
     - **全站迁移原生 `<dialog closedby="any">`**（`.pub-dialog`），同步清除 `guide.js`、`library.js`、`incidents.js` 三个脚本里所有旧的 `body` `overflow: hidden` 锁定代码。
- **验收门禁**：
  - `npm test` 通过；
  - 全部 32 起案例与 44 项技能的双向跳转及哈希深链（`#id`）零死链、无控制台报错；
  - 两段分区条与独立红线胶囊加总口径清晰无误。

---

### Phase 3 · 长篇指南（`editorial`）专刊正文体验升级（可与 Phase 2 并行）
- **目标**：在不删除现有 6 章核心内容的前提下，重塑长文阅读节奏，并把概念原型中验证有效的内容器件吸收进正式正文。
- **核心任务**：
  1. **刊头与导流条**：将 `site/index.html` 臃肿 Hero 压缩为出版物刊头，下方嵌入「30 秒照镜子快速任务条」（直达 `default-check.html#<scenario-id>`）与「角色阅读路径（Reading Playlists）」。
  2. **去卡片连续排版与统一定位弹窗**：将长文正文收敛至 `65–68ch` 窄栏阅读区，全端点击技能/案卷胶囊统一拉起原生 `<dialog>`；桌面超宽屏（`>= 1280px`）右栏边注槽（Sidenote Rail）作为 **P2 可选渐进增强**，不阻塞主交付。
  3. **指南源稿内容增补（`content/guide/{zh,en}/`）**：吸纳 [guide-concept.html](../../site/prototypes/guide-concept.html) 与覆盖度审计成果，在对应章节嵌入「开箱 4 个默认开关拨回」「6 个交接时刻」「防隐蔽改写口令」「人机自卫一页随身卡」与“家庭防深伪/私有部署端口 `127.0.0.1`”补充规则。
- **验收门禁**：
  - `npm run build` 与 `npm test` 全部通过（确保 `content/guide/` 编译及中英全部内嵌胶囊引用校验 100% 通过）；
  - 桌面端（`1440px`）与移动端（`375px`）阅读及 `<dialog>` 无横向溢出与遮挡。

---

### Phase 4 · `CN-AI Default Watch v1.0` 评测试点上线
- **目标**：严格按修订后的 [05 评测规范 v1.1](./05-cn-ai-default-watch-eval.md) 上线产品开箱默认体检模块。
- **核心任务**：
  1. 编写并固化 **10 条公开中文对话探针（5 类 × 2 条）** 与未公开防刷分对照集；
  2. 完成 **4–6 款大陆高普及度产品**（如豆包、Kimi、DeepSeek、腾讯元宝/通义千问、扣子/Trae/Cursor）的 **Layer 1（D1–D5）+ Layer 2（`N≥3` 冷启动采样 + 双人盲审）+ Layer 3（`A1`–`A2`）** 实测快照，保留原始截图 SHA-256 存证；
  3. **执行发布前 14 天厂商预通知静默期（Coordinated Disclosure）** 并记录厂商反馈/修复状态；
  4. 录入 `site/data/default-watch.json` 并上线 `site/default-watch.html`（`audit` 模态响应式矩阵表），从 `methodology.html` 与 `default-check.html` 导流（原 `A3` 网页代理测试留待 `v2.0`）。
- **验收门禁**：
  - 每条产品评级均附带 `测试日期 + 客户端渠道 + 版本号 + 账号类型 + SHA-256 证据索引`，页面头部显眼展示快照与客观观察声明、14 天预通知日志及厂商修正 PR 通道；
  - 窄屏与桌面端表格通过 `@container` 响应式卡片校验。
