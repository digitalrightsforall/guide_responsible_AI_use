# 人机分寸指北 · 页面与链接维护

2026-12-24。本版文档维护仓库主站源码 `guide/`（`content/`、`templates/`、`assets/`、`src/`、`data/`，编译输出到根目录 `site/`）。

## 阅读方式

全站可浏览 150 个公开页面（含 41 个专属反馈页），另保留 1 个隐藏页（`/recovery/`），合计 151 个规范路径（`152` 路由键）。顺序阅读单主线由 `guide/content/book.yaml` 编排，当前含 3 篇导读、18 个专题（共 21 次阅读跳转），末尾进入回顾。只想读导读的人可以在每章末尾直接进入下一章。场景选项通往行动页，按风险排查则通往相关专题。首页与导航中原先重复的两套场景入口现在共用同一套页面。

## 地址及职责

| 页面 | 例子 | 读者来这里做什么 |
| --- | --- | --- |
| 章节目录和章节 | /chapters/ · /chapters/privacy/#memory | 看主线，跳到原段落 |
| 风险图谱 | /risks/ · /risks/privacy/ | 按主题扫读风险 |
| 风险正文 | /risks/privacy/memory/#actions | 先看结论，按需跳转机制、案例、实验或做法 |
| 独立证据页 | /risks/privacy/memory/evidence/ | 核对案例、实验条件和出处 |
| 风险排查 | /explore/ · /explore/privacy/ | 从一种担心选择症状 |
| 场景与行动 | /scenarios/upload/ · /scenarios/upload/personal/ | 从具体任务查下一步 |
| 工具 | /tools/chat/ | 按能力逐项检查，勾选只保留在当前页面 |
| 章节练习 | /chapters/privacy/practice/ | 自测，查看选择解析 |
| 检索 | /search/?q=记忆 | 优先返回主题和标题匹配结果 |
| 说明与参与 | /about/evidence/ · /about/contribute/ | 理解风险等级、证据边界和修订流程 |

三条主线当前为 `privacy`、`judgment`、`control`。由 `guide/content/book.yaml` 与 `guide/src/routes.py` 维护规范根路径（`/` 起始、`trailingSlash: true`），全部 190 条历史 `.html`、退役路径与 v2.5 遗留地址通过 `guide/migrations/legacy-routes.json` 统一编译为 Vercel `vercel.json` 服务器端 301 永久重定向（含 `bench-fida.html`）。站点统一由 Vercel 托管，不在本地 `file://` 下离线浏览。

## 链接规则

| 形式 | 用途 |
| --- | --- |
| 深绿实心按钮 | 当前页面的主要行动 |
| 向右箭头和类别文字 | 站内进入新页。阅读导读用绿色，查风险用细分隔线，证据用蓝色，练习与行动用暖黄，反馈用虚线 |
| 下划线与向下或向上箭头 | 页内定位。章节使用专题标识作为锚点，避免改顺序后失效 |
| 方括号序号 | 定位具体引文并展开出处 |
| 蓝色下划线及右上箭头 | 外部原始资料，另开标签页 |
| 进度条和左右箭头 | 顺序阅读上一页与下一页 |
| 复制图标、下载符号、勾选框 | 本地操作，不进入其他页面 |

## 后续编辑

1. **指南编排与章节**：在 `guide/content/book.yaml` 维护阅读主线 `reading_order`、场景顺序与可按需启用的自定义栏目 `collections`；在 `guide/content/chapters/*.yaml` 编辑章节导读、导读段落 `beats` 与章末练习（全部使用稳定 `slug` 引用风险，与数组顺序无关）。
2. **风险正文与机制图**：在 `guide/content/risks/*.yaml` 维护风险摘要、等级、机制、实证、民间智慧与引用键；结构化机制示意图由 `guide/content/mechanisms.yaml` 定义并在 `guide/templates/components/macros.html` 渲染。实验轮数只解释研究设置，案例不能单独证明发生概率，模型差异需同时列明版本、任务和限制。
3. **场景、工具、独立单页与证据**：在 `guide/content/scenarios/*.yaml`、`guide/content/tools/*.yaml`、`guide/content/explore.yaml`、`guide/data/default-watch.json` 维护场景、工具核查与排查选项；独立单页位于 `guide/content/pages/*.md`；112 条一手出处与机器摘要集中维护于 `guide/content/sources.yaml` 与 `guide/content/evidence_meta.yaml`（`guide/src/knowledge.py` / `evidence_meta.py` 仅作只读兼容加载层）。
4. **模板、视觉变量与静态资产**：HTML 结构统一由 `guide/templates/`（Jinja2 模板与宏）负责；单一设计变量源为 `guide/content/tokens.json`，构建时由 `guide/src/theme.py` 同步生成 `site/css/tokens.css` 与 `site/bench-config.js`；手写 4 层样式位于 `guide/assets/css/{base,layout,components,pages}.css`，全部采用语义属性（`data-kind`、`data-severity`、`data-layout`、`data-accent`、`data-tier`、`data-printable`）驱动。正式插画位于 `guide/assets/art/manual.svg`、`chapter-1..3.svg`、`step-1..3.svg` 与各场景 SVG；编译产物统一输出至根目录 `site/`（清单在 `.build/site-manifest.json`），不要手动修改 `site/` 下的生成文件。
5. **构建与验证**：首次初始化隔离 Python 环境运行 `npm run setup:py`（基于 `requirements.txt` 安装 `PyYAML`、`Jinja2`、`Markdown` 到 `.venv/`）。日常修改后在仓库根目录执行 `npm run build && npm test`（覆盖站点可达性与引用交叉校验、文献目录校验、重排不变性、扩展性与注册表测试、视觉解耦与 6 场景扩展验收），必要时执行 `npm run baseline:check -- --approved guide/migrations/p6-approved-diffs.json`。`site/` 已加入 `.gitignore`，线上仅由 Vercel（`vercel.json`）构建并部署，GitHub Actions（`.github/workflows/deploy-pages.yml`）仅保留为 CI 校验；旧路径明细见 `guide/migrations/legacy-routes.json` 与 `guide/URL对照表.csv`。

## 验证边界

自动核对 151 个规范路径的可达性、内部链接、页内目标、插图、190 条 Vercel 301 重定向、`direct / transcluded / companion` 三来源引文全量交叉校验、21 次顺序阅读跳转、风险摘要与测评矩阵，以及 112 条读者端外部出处与上游 119 项资料清单（`reference/catalog.json`）是否一致。没有逐篇复核外部文献全文、判例状态、产品最新设置或所有统计结论。对外发布前仍需要人工资料审校。

## 测评对照更新

现有 13 个独立测评页，覆盖 63 个模型/智能体版本和 30 个指标，数据源位于 `guide/content/benchmarks/*.yaml`。入口为 `/benchmarks/`。复制单项链接打开固定资料页，复制组合链接使用 `models` 和 `metrics` 记录选项，`common=1` 表示只展示共同指标。PNG 导出在浏览器本地 Canvas 绘制，`guide/assets/bench.js` 读取构建期导出的 `site/bench-config.js`，兼容旧版序号参数的同时支持稳定语义指标 ID（见 `guide/migrations/benchmark-metric-ids.json`）。

保留不同模型版本，Claude 3.7 Sonnet 的两种大小写和分隔符写法已统一。相同显示名不保证后端快照相同。相同结果合写的版本拆开列出，均值和未区分模型的研究不进矩阵。没有录入的值显示横线。用户行为与 TrickyArena 整体结果保留独立卡片。筛选跨研究原值不构成统一安全评分。原表和研究版本仍需按原始出处审校。


## 新增页面与组件

- `/evidence/` 提供 112 条出处。按 `type` 和 `q` 筛选，`#src-` 加文献键可直接定位并展开对应摘要。完整引文与机器摘要由 `guide/content/sources.yaml`、`guide/content/evidence_meta.yaml` 维护，反链由 `guide/src/citations.py` 与 `guide/src/evidence_lib.py` 按 `direct / transcluded / companion` 三来源建图并在证据页仅展示一手直接引用页面。
- `/recovery/` 暂时隐藏（`status: unlisted`），保留原地址及范围内的补救内容，标注 `noindex`，不进入站点搜索和站内导航。
- `/about/developers/#watch` 展示待核查项目，数据源固定为 `guide/data/default-watch.json`。
- `/chapters/review/` 通过 `data-printable="pocket"` 提供可打印的五条提醒。打印样式仅作用于该页。
- 五层样式系统（`guide/content/tokens.json` -> `css/tokens.css` 与 `guide/assets/css/{base,layout,components,pages}.css`）基于 `data-kind`、`data-severity`、`data-layout`、`data-accent`、`data-tier` 与 `.choice-row` 等语义标识解耦中文文案与 DOM 顺序；百分比横条只编码数值大小，不指示优劣。


## 导航与阅读顺序

顶部品牌返回首页。全书目录、生活场景和风险图谱为常用入口，产品检查、测评对照与证据库在小屏合并为“工具与资料”。页脚提供阅读与探索、工具与资料、关于与参与。正文中只在连续阅读主线上显示上一页和下一页。场景选择、工具检查和练习保留各自的返回路径。核验隐藏页时检查正文链接、页脚、搜索索引和旧地址。

## 品牌与社区

名称、指北针与主题配置由 `guide/content/book.yaml`（`brand`）及章节 YAML 维护（`guide/src/brand.py` 读取暴露），设计令牌见 `guide/content/tokens.json`。页脚社区链接在新标签页打开 https://putongren.org/ ，独立于文献来源统计。测评图片在浏览器中生成，沿用 `bench-config.js` 同步的站点署名。

## 选题边界与旧链接（2026-12-22）

每个选题先回答三件事。系统在预测、生成或执行什么？哪一种能力局限或设计选择可能导致误用？使用者及受影响的人会承受什么后果，用户和平台各能做什么？

- 覆盖大语言模型、能调用工具的智能体和连续运行的智能体系统。即使没有恶意第三方，风险仍然成立。
- 不收录第三方诈骗、攻击演示、漏洞通告或通用网络防护。自己用生成素材发布时的许可和责任、助手执行错误、生成代码的可靠性仍然属于本书。
- 第二章第七节为 long-context，第三章第二节为 workflow。旧冒充、工具投毒、紧急转账等链接回到相应目录或场景入口，避免把不同主题当作同一文章。旧版资料包不覆盖。
- 反馈草稿记录具体分支标题和规范路径，留在本机。关于紧急求助的页面不增加反馈步骤。
