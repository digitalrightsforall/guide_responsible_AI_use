# 04 · 数据契约、构建流水线与工程门禁

- **版本**：`v3.1`
- **日期**：`2026-12-11`
- **状态**：`Active Spec`
- **适用范围**：`site/data/*.json`、`content/guide/`、`scripts/*.js`、`package.json` 及 CSS 编译工作流
- **关联文档**：[总纲 README](./README.md) · [02 信息架构](./02-information-architecture.md) · [06 实施路线图](./06-implementation-roadmap.md)

---

## 一、核心数据源与 Schema 契约

本项目采用**纯静态 JSON + Markdown 编译**模式，所有前端页面均由结构化数据直接驱动，严禁在 HTML 中硬编码重复的技能或案例正文。

### 1.1 技能库数据：[site/data/items.json](../../site/data/items.json)（44 项）
受 [scripts/verify-data.js](../../scripts/verify-data.js) 强制校验，每条技能记录必须包含以下核心字段：
- **基础标识与分类**：`id`（唯一 `kebab-case`）、`name`、`name_zh`、`title_zh`、`category`（严格限定为 `feed-to-ai` | `answers-to-trust` | `when-not-to-listen` | `can-publish-directly`）、`category_title_en` / `category_title_cn`、`type`（严格为 `SKILL.md`）、`url`
- **时序与实务价值**：`timing`（`pre-input` | `during-chat` | `pre-handoff` | `post-session`）、`timing_desc_en/cn`、`summary_en/cn`、`why_chosen_en/cn`、`why_care_en/cn`、`how_to_use_en/cn`
- **客户端与安装**：`clients`（真实适配客户端数组，禁止空泛宣称全平台通用）、`target_persona`、`action_type`（`install_code`）、`action_content`
- **普通人平替、边界与实证**（`Phase 0.5` 须补入 [scripts/verify-data.js](../../scripts/verify-data.js) 强制校验，当前脚本尚未覆盖）：
  - `status`（含 `stage_cn` / `stage_en`：开箱即用 vs 需配置依赖）
  - `manual_alternative_cn` / `manual_alternative_en`（网页端零代码平替做法）
  - `limitations_cn` / `limitations_en`（明确的安全边界与失效前提）
  - `regulatory_badges` / `regulatory_badges_en`、`standard_alignment`、`verification_criterion_cn/en`、`name_zh`

### 1.2 真实案例库数据：[site/data/incidents.json](../../site/data/incidents.json)（当前基线 32 起）
受 [scripts/validate-incidents.js](../../scripts/validate-incidents.js) 校验（`Phase 0.5` 须并入 `npm test`），核心字段包括：
- **标识与司法属性**：`id`、`title_zh` / `title_en`、`date`、`region`、`jurisdiction`、`case_number_status`（`actual_case_no` + `authority`）、`verification_level` / `verification_level_zh/en`、`status`、`source_status`、`fact_status`、`procedural_status`
- **立场与风险维度**：`user_stance`（当前基线：`irresponsible_user_sanctioned` **18 起** / `user_rights_infringed` **14 起**）、`lifecycle_risk_type`、`actor_persona`、`risk_category` / `risk_category_zh/en`
- **事实与联动**：`summary_zh/en`、`consequence_zh/en`、`key_takeaway_zh/en`、`sources[]`、`links.guide_chapters[]`、`links.countermeasure_skills[]`
  - **关键约定与 `Phase 0.5` 数据校准**：当 `links.countermeasure_skills` 为空数组 `[]` 时，前端**必须**渲染为 `.entity-redline`（「⛔ 零技能映射红线 · 法律/线下核验」），绝不允许留白或强行关联无关技能；同时按 [01 §3.1](./01-content-and-theory-strategy.md) 口径在 `Phase 0.5` 复核并分离“使用方零技能红线（含医疗/青少年危机/纯受害案）”与“创作者合规侧技能”。

### 1.3 Default 显影场景数据：[site/data/default-scenarios.json](../../site/data/default-scenarios.json)（现 v0.2 · 5 大场景）
服务于 [site/default-check.html](../../site/default-check.html)，现行结构及后续语言扩展建议：

```jsonc
{
  "version": "0.2.0-prototype",
  "scenarios": [
    {
      "id": "workplace-writing",
      "tab_label": "...",
      "tab_short_tag": "...",
      "defense_mode": "speedbump",     // 枚举: "speedbump" | "hybrid" | "redline"
      "defense_mode_label": "...",
      "user_entry": "...",
      "posture_badge": "...",
      "mental_default": ["..."],
      "system_default": ["..."],
      "dialogue_mirror": {             // 可选：仅对话层暗黑模式场景填写
        "title": "...",
        "source_note": "...",
        "user_prompt": "...",
        "dark_reply": "...",
        "dark_annotations": [{ "phrase": "...", "pattern": "...", "risk": "..." }],
        "healthy_reply": "..."
      },
      "drift_checklist": [             // 可选：实时滑坡自测复选框
        { "id": "...", "label": "...", "severity": "amber | red" }
      ],
      "drifts": [
        { "title": "...", "trigger": "...", "consequence": "...", "incident_ids": ["..."] }
      ],
      "target_state": "...",
      "quick_prompts": [{ "label": "...", "text": "..." }], // 可选：零门槛口令
      "skill_groups": [{ "label": "...", "skill_ids": ["..."] }], // redline 模式允许为 []
      "redline_rules": [{ "title": "...", "detail": "..." }]     // 可选：硬停机红线
    }
  ]
}
```
- **完整性约束**：所有 `incident_ids[]` 必须存在于 `incidents.json`；所有 `skill_ids[]` 必须存在于 `items.json`。当 `defense_mode === "redline"` 时，`skill_groups` 必须为空数组且 `redline_rules` 不可为空。
- **双语演进建议（Phase 1B）**：如未来提供英文导览，建议单独拆出 `site/data/default-scenarios.en.json` 或轻量摘要文件，避免在同文件内逐字段加 `_en` 后缀导致 Schema 膨胀翻倍。

### 1.4 指南源稿与编译产物
- 源稿：`content/guide/metadata.json` + `content/guide/{zh,en}/chapter-1..6.md`
- **现网引用写法与门禁漏洞修复（`Phase 0.5`）**：经代码核查，现行章节正文中全部使用的是 JS 模板语法 `makePill('<id>')` 与 `makeIncidentPill('<id>')`，而非早期的 `[skill:]` / `[incident:]` 方括号记号，导致 [scripts/verify-guide.js](../../scripts/verify-guide.js) 实际匹配为 0 而出现“假绿”（且其注释提及的章节锚点校验也未实现）。`Phase 0.5` 必须修复 `verify-guide.js` 以真实匹配 `makePill` / `makeIncidentPill` 及锚点；同时清理 `content/guide/zh/chapter-4.md`（7 处）与 `site/incidents.html`（3 处）遗留的 `U+FFFD` 乱码。
- 编译脚本：[scripts/build-guide.js](../../scripts/build-guide.js) → 输出 [site/data/guide-content.json](../../site/data/guide-content.json) 与 [site/js/guide-content-cache.js](../../site/js/guide-content-cache.js)（支持本地 `file://` 或无网络延迟首屏水合）。

### 1.5 规划中评测数据：`site/data/default-watch.json`（Phase 4）
- 承载 `CN-AI Default Watch v1.0` 的产品快照评级（详见 [05 评测规范](./05-cn-ai-default-watch-eval.md)），每条记录强绑定 `snapshot_date`、`client_version`、`account_tier` 与 `evidence_urls[]`。

---

## 二、构建、同步与本地开发流水线

所有工程命令均声明在 [package.json](../../package.json)：

| 命令 | 底层脚本 | 用途与触发时机 |
| :--- | :--- | :--- |
| `npm test` | 现行：`node -c site/js/*.js scripts/*.js && ...`<br>**`Phase 0.5` 目标**：逐文件 `node --check` + `verify-data.js` + 修复后 `verify-guide.js` + `validate-incidents.js` | **每次改动必跑的基础门禁**。⚠️ 注：现行 `node -c` 传入多个通配文件时 Node 仅检查第一个文件，导致其余业务 JS 未受语法检查，须在 `Phase 0.5` 改为循环逐文件检查 |
| `npm run test:remote` | `node scripts/verify-remote.js` | 外部开源仓库链接可达性巡检（HTTP 2xx/3xx） |
| `npm run build:guide` | `node scripts/build-guide.js` | 修改 `content/guide/` 后重新编译 `guide-content.json` 与 `guide-content-cache.js` |
| `npm run sync:layout` | `node scripts/sync-layout.js` | 修改共享布局模块后同步静态页面的 Header / Mobile Nav / Footer 骨架 |
| `npm run build:css` | `npx tailwindcss -i site/css/input.css -o site/css/tailwind.css --minify` | 生产构建压缩 Tailwind CSS（对应 `--watch` 为 `npm run dev:css`） |
| `npm run build` | `build-guide.js && generate-readmes.js && sync-layout.js`（`Phase 0.5` 须并入 `build:css`） | **全量构建**：同步生成双语指南 JSON、根级 `README.md`/`README_CN.md`、CSS 与全站布局 |
| `npm run serve` | `node scripts/serve.js` | 启动本地无缓存静态预览服务器（默认端口 `3000` 与 `3030`） |

### 工程红线（Tailwind & 脚本校验）
1. **Tailwind 扫描收窄与重编（`Phase 0.5` 急修）**：现行 [tailwind.config.js](../../tailwind.config.js) 使用 `./site/**/*.{html,js}` 误扫描 `site/prototypes/` 与 556KB 的 `site/js/guide-content-cache.js`；且 [site/css/tailwind.css](../../site/css/tailwind.css) 自 10 月后未重编，导致 12 月新建的 `default-check.html` 与 `methodology.html` 中大量类名（如 `max-w-6xl`、`lg:grid-cols-4`、`gap-5`）尚未打入生产 CSS。`Phase 0.5` 须排除 `site/prototypes/` 与缓存大文件后重编 `tailwind.css`，并将 `npm run build:css` 并入 `npm run build`。
2. **新增门禁规划**：
   - `Phase 0.5`：修通 `node --check` 逐文件检查、`verify-guide.js`（`makePill`/`makeIncidentPill`）与 `verify-data.js` 全字段校验，并将 `validate-incidents.js` 与 `validate-references.js` 接入 `npm test`；
   - `Phase 1A`：新增 `scripts/verify-scenarios.js` 校验 `default-scenarios.json` 枚举与对 `items.json` / `incidents.json` 的 100% 引用完整性，并加入计数基线同步机制。

---

## 三、合规声明与实证数据纪律

1. **非官方认证透明声明**：所有技能与案例标注的 PIPL、TC260-005（`Phase 0.5` 需复核具体标准全称与编号）、SPDX 等法规标准标签，属于社区维护团队基于技术机制所做的**合规参考映射**，页面必须明示“不构成官方机构授权认证或法律意见”。
2. **隐私与统计如实披露**：用户自检勾选框（`drift_checklist`）、语言与深浅色偏好均仅在用户本地浏览器内存或 `localStorage` 中运行，**绝不**上传任何用户输入或勾选行为；同时须在隐私声明与页脚**如实披露**生产页所加载的 `/_vercel/insights/script.js`（`@vercel/analytics` 无 Cookie 聚合页面访问量统计），避免表述为绝对“零统计”。
3. **只精选不生造**：不得虚构不存在的 GitHub `SKILL.md` 仓库、虚构司法案号或捏造实验统计数字；任何外部引用必须核对原始链接或论文原文。
