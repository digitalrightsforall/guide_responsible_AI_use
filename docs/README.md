# 文档中心总索引 (`docs/`)

本仓库的规范、历史档案与原型资源统一按以下结构组织，确保“唯一事实来源（Single Source of Truth）”清晰、历史演进可追溯、探索性原型不污染生产页面。

---

## 一、核心入口

| 目录 / 文档 | 定位 | 适用场景 |
| :--- | :--- | :--- |
| **[`docs/spec/README.md`](./spec/README.md)** | **现行正式规范集（v3.1 Active Spec）** | 所有内容编写、信息架构调整、前端开发、数据 Schema 校验与评测工作流的唯一依据 |
| **[`docs/archive/README.md`](./archive/README.md)** | **历史规范归档索引（Read-Only）** | 追溯 v1（2026-09）、v2 升级路线（2026-10）、v2.5 过渡草案（2026-12）的设计脉络；禁止直接用于新开发 |
| **[`site/prototypes/README.md`](../site/prototypes/README.md)** | **探索性视觉与概念原型目录** | 查看与对比概念原型页面及其已被采纳 / 明确舍弃的设计决策 |

---

## 二、全仓库目录职责边界

```text
skill-4-responsible-AI-use/
├── docs/
│   ├── README.md                  # 本索引
│   ├── spec/                      # v3.1 现行规范集（00 总纲 + 01~06 模块化文档）
│   └── archive/                   # 历史规格与执行计划归档（只读）
├── content/guide/                 # 长篇指南源稿（metadata.json + zh/en 第 1–6 章 Markdown）
├── site/
│   ├── index.html                 # [生产] 实务长篇指南 (Field Guide)
│   ├── library.html               # [生产] 44 项开源实务技能库 (Skill Library)
│   ├── incidents.html             # [生产] 真实司法/监管案例库（以 incidents.json 及校验脚本为准，当前基线 32 起）
│   ├── default-check.html         # [Phase 1A 并网候选] Default 显影与滑坡自检页 (v0.2)
│   ├── methodology.html           # [Phase 1A 并网候选] 构建方法与理论决策图谱页（页脚/尾注入口）
│   ├── css/                       # style.css / input.css / tailwind.css / publication-modes.css
│   ├── js/                        # layout.js / guide.js / library.js / incidents.js / guide-content-cache.js
│   ├── data/                      # items.json / incidents.json / guide-content.json / default-scenarios.json
│   └── prototypes/                # 剥离出来的探索性概念原型 HTML（不直接对外路由）
├── scripts/                       # 构建、布局同步与自动化质检门禁脚本
├── README.md / README_CN.md       # 由 scripts/generate-readmes.js 生成维护的仓库说明
└── [非工程交付背景目录]           # paper/、ref/、reference/、responsible-ai-visual-redesign/（研究草稿与外部参考，不纳入站点构建）
```

---

## 三、文档演进与变更纪律

1. **先改 Spec 或同 PR 同步更新**：任何新增页面、调整导航结构、修改 JSON Schema 或变更视觉令牌的改动，必须在 `docs/spec/` 对应模块中同步记录，避免文档与代码漂移。
2. **废止即归档**：一旦某份规范被新架构整体替代，应移入 `docs/archive/` 并在索引标明替代去向，不在工作区保留多份互相矛盾的“现行草案”。
3. **链接与数据门禁**：修改任何 Markdown 文档或数据文件后，均须通过 `npm test` 及相对路径校验，保证文档与源码资产零断链。
