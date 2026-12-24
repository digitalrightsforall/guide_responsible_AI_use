# 人机分寸指北 · A Field Guide to Safe and Responsible AI Use

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![全站页面](https://img.shields.io/badge/独立页面-150%20页-174e42.svg)](https://rai.putongren.org/) [![循证出处](https://img.shields.io/badge/实证与法规出处-112%20条-8a2be2.svg)](https://rai.putongren.org/evidence/) [![测评对照](https://img.shields.io/badge/实证测评对比-13%20项研究-e76832.svg)](https://rai.putongren.org/benchmarks/) [![共建社区](https://img.shields.io/badge/共建社区-普通人的数字权利-orange.svg)](https://putongren.org/)

> **让 AI 知道多少，相信它多少，又让它做多少？**
>
> **《人机分寸指北》** 是由[**「普通人的数字权利」共创社区 (putongren.org)**](https://putongren.org/) 发起的公益实用手册。面向每天都在使用大语言模型和 AI 智能体的普通人、知识工作者、学生、写作者与开发者，把人机交互实证研究、安全测评与法规判例转化为具体可查的操作步骤与边界说明。

[English Version](README.md) | **中文版** | 📖 [在线阅读《人机分寸指北》](https://rai.putongren.org/) | 📚 [全站证据库](https://rai.putongren.org/evidence/) | 📊 [测评对照工具](https://rai.putongren.org/benchmarks/)

---

## 🌟 内容架构与三条阅读路径

围绕日常工作和生活里最具体的交接决策，全站由**三大主题主线**、**18 个风险专题**、**6 类日常场景**、**13 项交互式测评对照**与 **112 条可直达原件的证据出处**构成：

1. **📖 按章节顺序阅读（`/chapters/`）**
   - **第一章 · 数据与隐私（`privacy`）**：*该让 AI 知道多少？* 涵盖准标识符再识别（`identity`）、涉密与商密零上传红线（`secrets`）、删聊天与后台留存差异（`retention`）、跨会话自动记忆侧写（`memory`）、本地与云端处理边界（`local-cloud`）。
   - **第二章 · 互动与影响（`judgment`）**：*该相信 AI 多少？* 涵盖虚假引文与以机验机盲区（`sources`）、谄媚顺从与决策动摇（`influence`）、对话暗黑模式（`dark-patterns`）、健康问诊与情绪危机边界（`wellbeing`）、认知投降与伴学退步（`dependence`）、算法评价偏见与 AI 检测误判（`fairness`）、长文漏条件（`long-context`）、发布前授权与法规责任（`rights`）。
   - **第三章 · 委托与控制（`control`）**：*该让 AI 做多少？* 涵盖网盘与邮箱过宽授权（`permissions`）、多助手接力语义漂移（`workflow`）、自动执行改代码与删库（`execution`）、网页代理下单与暗黑勾选（`checkout`）、有效人类监督与确认疲劳（`oversight`）。

2. **🧭 按生活场景速查（`/scenarios/`）**
   - 无需上传文件或填写个人资料，两次选择直达「继续 / 核验 / 限制 / 停止」行动建议：
     - 上传文件或照片（`upload`）
     - 核实 AI 的回答或长文摘要（`verify`）
     - 聊心事、问健康或伴学（`support`）
     - 撰写并发布内容（`publish`）
     - 连接邮箱、网盘或代码目录（`connect`）
     - 让 AI 代办、填表或下单（`shop`）

3. **🔍 风险图谱、工具检查、测评对照与证据库（`/risks/` · `/tools/` · `/benchmarks/` · `/evidence/`）**
   - **风险排查与图谱（`/explore/` · `/risks/`）**：按担心症状或主题直达专题页，清晰分开「风险等级 / 个人可控边界 / 实证有效做法 / 民间经验 / 平台与法律责任」。
   - **工具类型自查清单（`/tools/`）**：针对对话助手、搜索写作助手、邮箱网盘助手、浏览器与编程智能体提供逐项排查清单。
   - **测评对照视图（`/benchmarks/`）**：覆盖 DarkBench、ELEPHANT、PARROT、SwayBench、SycoEval-EM、FIDA-Bench 等实证研究，支持按研究与模型版本组合筛选、并在浏览器本地生成 PNG 对比图，同时明示研究口径与不可横跨直接打分的限制。
   - **证据与上游文献档案（`/evidence/` · `reference/`）**：站内收录按类型筛选的一手出处；上游 [`reference/`](reference/README.md) 另行维护研究论文与官方标准台账（含中外模型迁移度与社会法制双轴适用性评级），经由脚本双向校验。

---

## 🗂️ 仓库目录结构

```text
.
├── guide/                          # 《人机分寸指北》核心源码与资源
│   ├── content/                    # 单一 YAML/Markdown 内容源（book、tokens、chapters、risks、scenarios、tools、benchmarks、evidence、pages、updates.yaml）
│   ├── templates/                  # Jinja2 页面模板与可复用组件宏
│   ├── src/                        # Python 静态生成与校验引擎（loader、registry、relations、citations、theme、renderer、search、routes、build、verify）
│   ├── assets/                     # 手写 4 层 CSS（css/）、交互 JS（app.js / bench.js）与 SVG 插画（art/）
│   ├── data/default-watch.json     # 产品默认行为核查维度数据
│   └── migrations/                 # P0–P6 冻结历史路由（190 条 301）、测评指标 ID 与基线快照
├── site/                           # 自动编译输出目录（已加入 .gitignore，仅由 Vercel 云端构建部署）
├── .build/                         # 自动生成的构建清单（site-manifest.json，已加入 .gitignore）
├── reference/                      # 上游研究文献与官方标准档案库（119 项研究：论文、预印本、法规标准）
├── scripts/
│   ├── run-py.js                   # 隔离 Python .venv 引导器（PyYAML / Jinja2 / Markdown）
│   ├── validate-references.js      # reference/ 与构建清单的双向一致性校验
│   ├── updates.py                  # updates.yaml 同步 README 与 `--since <git-ref>` 变更摘要工具
│   ├── baseline.py & test-*.py     # 基线差分校验与 P1–P7 回归/扩展验收套件
│   └── serve.js                    # 支持目录路由、301 重定向与无缓存的本地预览服务器
├── docs/
│   ├── risk-meta-framework.md      # 风险元框架与架构规范 v1.0
│   ├── guide-maintenance.md        # 现行站点导航、选题边界与维护手册
│   ├── architecture-refactor-plan.md # 已完成实施的 P0–P7 架构重构方案
│   ├── eval/                       # 产品默认行为测评探针说明
│   └── archive/                    # 只读历史设计文档与原型说明归档
├── .agents/skills/                 # 项目内置 Agent 技能（文献入库 SOP、文本润色）
├── AGENTS.md / DESIGN.md           # Agent 协作准则与视觉/交互设计基线
├── vercel.json                     # Vercel 云端构建（`npm run setup:py && npm run build && npm test`）与 190 条 301 重定向
└── package.json
```

> [!NOTE]
> **需要查找早期 v2.5 版本的「44 项 `SKILL.md` 技能库与 31 起案例库」？**
> 早期版本已完整保存在 Git 标签 **`v2.5-legacy`**（归档分支 `archive/v2.5-legacy`）中，可随时检出对照。新版根目录站点 `site/` 已为旧地址（`library.html`、`incidents.html`、`default-check.html`、`default-watch.html`、`methodology.html`）自动保留平滑跳转页。

---

## 🧪 本地构建与校验指令

需要 **Python 3.10+** 与 **Node.js 18+**：

```bash
# 0. 初始化隔离 Python 环境（.venv，锁定 requirements.txt）
npm run setup:py

# 1. 从 guide/ 编译生成完整的 site/ 静态站点
npm run build

# 2. 执行全量自动化质检（站点、文献台账、P1–P7 回归/扩展与 README 更新同步校验）
npm test

# 3. 启动本地预览服务器（http://localhost:3000，含 301 重定向）
npm run serve
```

单项校验与辅助命令：
- `npm run verify`：执行 `node scripts/run-py.js guide/src/verify.py`
- `npm run test:refs`：执行 `node scripts/validate-references.js`
- `npm run updates:sync`：将 `guide/content/updates.yaml` 同步至 `README.md` / `README_CN.md`
- `npm run updates:since -- <git-ref>`：汇总自 `<git-ref>` 以来的风险与出处变更

---

## 🕒 最近更新

<!-- UPDATES:START -->
| 日期 | 类型 | 摘要 |
| :--- | :--- | :--- |
| `2026-12-24` | 结构调整 | 完成 P0–P7 工程架构重构：内容全面迁入 YAML/Markdown（guide/content/），分离 Jinja2 模板与五层样式（tokens.json 单源同步），切换 Vercel 规范根路径与 190 条 301 重定向。 |
| `2026-12-23` | 新增实证 | 完成第一批研究文献纳入与 56 份 PDF 原文归档，上游研究台账扩至 119 项、读者端证据库扩至 112 条可核验出处，同步更新跨会话记忆、谄媚影响与智能体执行风险依据。 |
| `2026-12-23` | 结构调整 | 发布风险元框架与架构规范 v1.0（docs/risk-meta-framework.md），并在“关于指南”页公开对照 MIT AI Risk Repository 的三层覆盖边界。 |
| `2026-12-23` | 版本发布 | 将《人机分寸指北》升格为主站（rai.putongren.org），并将早期 v2.5 技能库与案例库永久归档至 Git 标签 v2.5-legacy。 |
| `2026-10-28` | 视觉迭代 | 完成全站无障碍细节、证据库检索筛选与多路径交叉链接审查修订。 |

完整记录见 [`rai.putongren.org/about/#updates`](https://rai.putongren.org/about/#updates)（唯一数据源：[`guide/content/updates.yaml`](guide/content/updates.yaml)）。
<!-- UPDATES:END -->

---

## 🤝 参与贡献与开源协议

欢迎补充一手文献、法律判例与可读性改进建议！提交前请先阅读 [`CONTRIBUTING.md`](CONTRIBUTING.md) 与 [`docs/guide-maintenance.md`](docs/guide-maintenance.md)。

[MIT License](LICENSE) © 2026 普通人的数字权利 (putongren.org) & Responsible AI Use Contributors
