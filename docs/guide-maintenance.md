# 人机分寸指北 · 页面与链接维护

2026-12-22。本版文档维护仓库主站源码 `guide/`（编译输出到根目录 `site/`）。

## 阅读方式

全站可浏览 150 个独立页面（含 17 个回答专属反馈页），另保留 1 个隐藏页（`/recovery/`）。顺序阅读含 3 篇导读、18 个专题，末尾进入回顾。只想读导读的人可以在每章末尾直接进入下一章。场景选项通往行动页，按风险排查则通往相关专题。首页与导航中原先重复的两套场景入口现在共用同一套页面。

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

三条主线共用 privacy、judgment、control。由 routes.py 维护路径，旧 .html 地址在 HTTP(S) 下借助脚本转向对应页面并保留查询和锚点。未开启脚本时旧页仍有完整正文。部署需支持目录默认文档 index.html。站点可置于子目录。正式域名确定后再配置服务器端永久重定向。直接打开本地文件时启用 JavaScript，分享前使用实际部署地址。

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

1. 在 `guide/src/stream_guides.py` 编辑三章连续故事。beat 的 slug 必须对应 `knowledge.py` 中的同一专题。章节路线短标题在 `reading.py`。
2. 在 `guide/src/knowledge.py` 维护摘要、控制边界、证据和出处。实验轮数只解释研究设置。案例不能单独证明发生概率，模型差异需同时列明版本、任务和限制。
3. `guide/src/content.py` 管理场景选项与工具，`guide/src/build.py` 管理行动分支和检查清单（`default-watch.json` 位于 `guide/data/default-watch.json`）。新增选项时同步检查 `routes.py` 中的答案标识、`build.py` 中的风险对应关系和 `guide/assets/app.js` 的搜索别名。
4. 在 `guide/src/layout.py`、`guide/src/reading.py` 和 `guide/assets/guide.css`（及 `style.css` / `field.css` 等手写资源）维护页面结构和视觉规则。正式插画位于 `guide/assets/art/manual.svg` 和 `step-1.svg` 至 `step-3.svg`；编译产物统一输出至根目录 `site/`，不要手动修改 `site/` 下的生成文件。
5. 在仓库根目录执行 `npm run build && npm test`（等价于 `python3 -B guide/src/build.py && python3 -B guide/src/verify.py && node scripts/validate-references.js`）。`site/` 目录已加入 `.gitignore`，部署时由 Vercel（`vercel.json`）与 GitHub Pages 在云端自动构建并发布整个 `site/`；旧路径与新路径对照见 `guide/URL对照表.csv`。

## 验证边界

自动核对 150 个独立页面的可达性、内部链接、页内目标、插图、旧地址映射（含 v2.5 遗留路由跳转）、21 次阅读跳转、风险摘要与基准表分布，以及 84 个外部 URL 与资料清单是否一致。浏览器抽查包含旧地址带查询和锚点、引用展开、章节回跳、检索、工具勾选和离线首页进入第一章。没有逐篇复核外部文献全文、判例状态、产品最新设置或所有统计结论。对外发布前仍需要资料审校。

## 测评对照更新

现有 13 个独立测评页，组合界面覆盖 63 个版本和 30 个指标。入口为 /benchmarks/。复制单项链接打开固定资料页，复制组合链接使用 models 和 metrics 记录选项，common=1 表示只展示共同指标。公开分享需要将 site 发布到可访问的地址。PNG 在浏览器本地绘制，不上传数据。

原始表为 `guide/src/knowledge.py` 的 benchmarks，路径和名称由 `guide/src/routes.py` 的 specs 定义。`guide/src/benchmarks.py` 从表格提取同一研究、同一条件下的指标，生成站内卡片、独立页和 `bench-data.js`。`guide/assets/bench.js` 处理筛选与导出。当前用研究键和指标序号标识指标，维护时新指标须追加，已有序号不得重排或复用。

保留不同模型版本，Claude 3.7 Sonnet 的两种大小写和分隔符写法已统一。相同显示名不保证后端快照相同。相同结果合写的版本拆开列出，均值和未区分模型的研究不进矩阵。没有录入的值显示横线。用户行为与 TrickyArena 整体结果保留独立卡片。筛选跨研究原值不构成统一安全评分。原表和研究版本仍需按原始出处审校。


## 新增页面与组件

- `/evidence/` 提供 84 条出处。按 type 和 q 筛选，#src- 加文献键可直接定位并展开对应摘要。完整引文与机器摘要由 `guide/src/evidence_meta.py` 维护，引用回链由 `guide/src/evidence_lib.py` 生成。
- `/recovery/` 暂时隐藏，保留原地址及范围内的补救内容，标注 noindex，不进入站点搜索和站内导航。
- `/about/developers/#watch` 展示待核查项目，数据源固定为 `guide/data/default-watch.json`。
- `/chapters/review/` 提供可打印的五条提醒。打印样式仅作用于该页。
- `guide/assets/edition.css` 集中管理本轮样式。单项图按表格列数选择宽度，测评组合图仅输出当前显示行。百分比横条只编码数值大小，不指示优劣。


## 导航与阅读顺序

顶部品牌返回首页。全书目录、生活场景和风险图谱为常用入口，产品检查、测评对照与证据库在小屏合并为“工具与资料”。页脚提供阅读与探索、工具与资料、关于与参与。正文中只在连续阅读主线上显示上一页和下一页。场景选择、工具检查和练习保留各自的返回路径。核验隐藏页时检查正文链接、页脚、搜索索引和旧地址。

## 品牌与社区

名称、指北针和三个章节主题由 `guide/src/brand.py` 维护，样式见 `guide/assets/brand.css`。页脚社区链接在新标签页打开 https://putongren.org/ ，独立于文献来源统计。测评图片在浏览器中生成，沿用站点署名。

## 选题边界与旧链接（2026-12-22）

每个选题先回答三件事。系统在预测、生成或执行什么？哪一种能力局限或设计选择可能导致误用？使用者及受影响的人会承受什么后果，用户和平台各能做什么？

- 覆盖大语言模型、能调用工具的智能体和连续运行的智能体系统。即使没有恶意第三方，风险仍然成立。
- 不收录第三方诈骗、攻击演示、漏洞通告或通用网络防护。自己用生成素材发布时的许可和责任、助手执行错误、生成代码的可靠性仍然属于本书。
- 第二章第七节为 long-context，第三章第二节为 workflow。旧冒充、工具投毒、紧急转账等链接回到相应目录或场景入口，避免把不同主题当作同一文章。旧版资料包不覆盖。
- 反馈草稿记录具体分支标题和规范路径，留在本机。关于紧急求助的页面不增加反馈步骤。
