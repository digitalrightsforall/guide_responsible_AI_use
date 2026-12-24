# 文档中心总索引 (`docs/`)

本仓库的维护文档、历史档案与文献规范统一按以下结构组织，确保“唯一事实来源（Single Source of Truth）”清晰、历史演进可追溯。

---

## 一、核心入口

| 文档 / 目录 | 定位 | 适用场景 |
| :--- | :--- | :--- |
| **[`docs/risk-meta-framework.md`](./risk-meta-framework.md)** | **《人机分寸指北》风险元框架与架构规范（`v1.0` Active）** | 风险范围坐标、三层多对多图谱、五轴元模型、稀疏触发因子边界与四方责任推导规则 |
| **[`docs/guide-maintenance.md`](./guide-maintenance.md)** | **《人机分寸指北》站点导航、路由与维护指南（Active）** | 正文编写、选题边界（2026-12-22）、页面路由、测评矩阵与构建校验 |
| **[`docs/architecture-refactor-plan.md`](./architecture-refactor-plan.md)** | **《人机分寸指北》工程架构重构设计方案（`v1.1` · Ready for Implementation）** | 现状技术债基线、架构决策记录（ADR-1~11）、目标内容模型与 P0–P7 分阶段演进方案 |
| **[`DESIGN.md`](../DESIGN.md)** | **视觉与交互设计规范** | 设计参数、版式、插画、组件与交互状态 |
| **[`reference/SCOPE_AND_SCHEMA.md`](../reference/SCOPE_AND_SCHEMA.md)** | **上游研究文献档案规范（`v2.0` Active）** | 文献入库范围、中外双轴适用性标尺与上下游双层双向门禁契约 |
| **[`docs/archive/README.md`](./archive/README.md)** | **历史规范与原型文档归档（Read-Only）** | 追溯 v1、v2、v2.5 草案、v3 原型说明及 v3.1 早期系统规格；禁止直接用于新开发 |

---

## 二、全仓库目录职责边界

```text
skill-4-responsible-AI-use/
├── guide/
│   ├── src/                       # [源码] Python 站点构建器、正文与知识库（build.py / knowledge.py / routes.py 等）
│   ├── assets/                    # [源码] 手写 CSS、JS（app.js / bench.js）与 SVG/WebP 插画资源
│   ├── data/                      # [源码] 产品核查维度（default-watch.json）
│   └── URL对照表.csv               # 旧扁平文件名与现行分层路径对照表
├── site/                          # [构建产物] 已加入 .gitignore，由 Vercel / GitHub Pages 云端构建部署（本地运行 npm run build 生成）
├── reference/                     # [核心档案] 上游研究文献台账（catalog.json / SCOPE_AND_SCHEMA.md / files / notes）
├── scripts/                       # 双向门禁校验（validate-references.js）与本地预览服务（serve.js）
├── docs/                          # 现行元框架与维护文档（risk-meta-framework.md / guide-maintenance.md）、评测参考（eval/）与只读归档（archive/）
├── AGENTS.md / DESIGN.md          # 协作规则与视觉基线
└── README.md / README_CN.md       # 仓库中英双语说明文档
```

---

## 三、文档演进与变更纪律

1. **只改源码，不改产物**：所有页面与文案修改均在 `guide/src/`、`guide/assets/` 或 `guide/data/` 中完成；`site/` 为自动生成产物，不得手工直接编辑。
2. **废止即归档**：早期版本的工程计划或原型说明统一归入 `docs/archive/` 并在索引标明替代去向。
3. **验证门禁**：任何涉及内容、链接、测评表或文献台账的修改完成后，须运行 `npm run build && npm test` 确认全部校验通过。
