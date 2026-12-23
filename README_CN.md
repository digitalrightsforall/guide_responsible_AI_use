# 人机分寸指北 · A Field Guide to Safe and Responsible AI Use

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![全站页面](https://img.shields.io/badge/独立页面-150%20页-174e42.svg)](https://rai.putongren.org/) [![循证出处](https://img.shields.io/badge/实证与法规出处-84%20条-8a2be2.svg)](https://rai.putongren.org/evidence/) [![测评对照](https://img.shields.io/badge/实证测评对比-13%20项研究-e76832.svg)](https://rai.putongren.org/benchmarks/) [![共建社区](https://img.shields.io/badge/共建社区-普通人的数字权利-orange.svg)](https://putongren.org/)

> **让 AI 知道多少，相信它多少，又让它做多少？**
>
> **《人机分寸指北》** 是由[**「普通人的数字权利」共创社区 (putongren.org)**](https://putongren.org/) 发起的公益实用手册。面向每天都在使用大语言模型和 AI 智能体的普通人、知识工作者、学生、写作者与开发者，把人机交互实证研究、安全测评与法规判例转化为具体可查的操作步骤与边界说明。

[English Version](README.md) | **中文版** | 📖 [在线阅读《人机分寸指北》](https://rai.putongren.org/) | 📚 [全站证据库](https://rai.putongren.org/evidence/) | 📊 [测评对照工具](https://rai.putongren.org/benchmarks/)

---

## 🌟 内容架构与三条阅读路径

围绕日常工作和生活里最具体的交接决策，全站由**三大主题主线**、**18 个风险专题**、**6 类日常场景**、**13 项交互式测评对照**与 **84 条可直达原件的证据出处**构成：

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
│   ├── src/                        # Python 静态生成与校验门禁模块
│   │   ├── build.py                # 同步 assets 并编译全量 HTML/JS 至 site/
│   │   ├── verify.py               # 全站质检门禁（路由、引文出处、测评矩阵与重定向）
│   │   ├── stream_guides.py        # 三章连续导读故事正文
│   │   ├── knowledge.py            # 风险专题正文、机制、实证与引文出处定义
│   │   ├── evidence_meta.py        # /evidence/ 页面完整引文与摘要元数据
│   │   ├── content.py              # 日常场景、专题索引与工具检查清单
│   │   ├── benchmarks.py           # 测评对比数据提取与 bench-data.js 导出
│   │   ├── routes.py               # 分层目录路由、历史跳转、robots.txt 与 sitemap.xml
│   │   └── layout.py / reading.py / practice.py / plates.py / brand.py / evidence_lib.py
│   ├── assets/                     # 手写 CSS、前端 JS（app.js / bench.js）与 SVG/WebP 插画
│   ├── data/default-watch.json     # 产品默认行为核查维度数据
│   └── URL对照表.csv               # 扁平文件名与现行分层路径对照表
├── site/                           # 自动编译输出目录（已加入 .gitignore，由 Vercel 与 GitHub Pages 云端自动构建发布）
├── reference/                      # 上游研究文献与官方标准档案库（学术论文、预印本、法规标准）
├── scripts/
│   ├── validate-references.js      # reference/ 与 guide/src/ 的双向一致性校验
│   └── serve.js                    # 支持目录路由与无缓存的本地预览服务器
├── docs/
│   ├── guide-maintenance.md        # 现行站点导航、选题边界与维护手册
│   ├── eval/                       # 产品默认行为测评探针说明
│   └── archive/                    # 只读历史设计文档与原型说明归档
├── .agents/skills/                 # 项目内置 Agent 技能（文献入库 SOP、文本润色）
├── AGENTS.md / DESIGN.md           # Agent 协作准则与视觉/交互设计基线
├── vercel.json                     # Vercel 云端构建配置（执行 npm run build && npm test 并发布 site）
└── package.json
```

> [!NOTE]
> **需要查找早期 v2.5 版本的「44 项 `SKILL.md` 技能库与 31 起案例库」？**
> 早期版本已完整保存在 Git 标签 **`v2.5-legacy`**（归档分支 `archive/v2.5-legacy`）中，可随时检出对照。新版根目录站点 `site/` 已为旧地址（`library.html`、`incidents.html`、`default-check.html`、`default-watch.html`、`methodology.html`）自动保留平滑跳转页。

---

## 🧪 本地构建与校验指令

需要 **Python 3.10+** 与 **Node.js 18+**：

```bash
# 1. 从 guide/ 编译生成完整的 site/ 静态站点
npm run build

# 2. 执行全量自动化质检（站点页面与链接检查 + 上游文献双向校验）
npm test

# 3. 启动本地预览服务器（http://localhost:3000）
npm run serve
```

单项校验命令：
- `npm run verify`：执行 `python3 -B guide/src/verify.py`
- `npm run test:refs`：执行 `node scripts/validate-references.js`

---

## 🤝 参与贡献与开源协议

欢迎补充一手文献、法律判例与可读性改进建议！提交前请先阅读 [`CONTRIBUTING.md`](CONTRIBUTING.md) 与 [`docs/guide-maintenance.md`](docs/guide-maintenance.md)。

[MIT License](LICENSE) © 2026 普通人的数字权利 (putongren.org) & Responsible AI Use Contributors
