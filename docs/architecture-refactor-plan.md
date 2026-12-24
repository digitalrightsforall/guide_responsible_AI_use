# 《人机分寸指北》工程架构重构设计方案

- **文档版本**：`v1.1`（`已完成实施 P0–P7` · `2026-12-24`）
- **编制日期**：`2026-12-24`
- **关联规范**：[`docs/risk-meta-framework.md`](./risk-meta-framework.md) · [`docs/guide-maintenance.md`](./guide-maintenance.md) · [`DESIGN.md`](../DESIGN.md) · [`reference/SCOPE_AND_SCHEMA.md`](../reference/SCOPE_AND_SCHEMA.md)
- **版本修订记录（`v1.0-draft` → `v1.1`）**：修正 41 个反馈页、225 条未独立登记引文及 `guide/URL对照表.csv` 遗漏 `bench-fida.html` 的统计口径；补齐独立阅读编排与静态站单主线约束、正交状态模型、3 类引文来源、`canonical_path` 与 `Entity/Page` 分离、双格式边界及 `catalog.json` 非风险实体兼容规则；将 Vercel 路由/托管切换拆分为可独立回退的 P4 阶段；移除对话临时编号，改写为自包含决策说明。

---

## 一、重构背景与现状诊断基线

### 1.1 产品演进目标

《人机分寸指北》（`A Field Guide to Safe and Responsible AI Use`）目前已跑通从上游研究台账（`reference/`）到读者端静态站点（`site/`）的完整生产闭环，具备零成本静态托管、快速构建与严密内容校验的基础。

随着项目进入长期维护阶段，工程架构需要同时支撑三个方向的**独立演进**：

1. **知识持续增长**：不断吸收新研究、新判例、新风险专题、使用案例与操作方法。
2. **编辑灵活重组**：在不破坏风险知识稳定身份的前提下，按读者需要调整章节顺序、增删指南篇目、组合跨风险专题文章。
3. **呈现自主演进**：独立调整页面版式、交互组件与视觉设计系统，不牵动正文数据与关联关系。

归结为一句话：**让《人机分寸指北》同时具备“一本书的阅读体验”与“一个知识库的增长能力”。**

### 1.2 现状基线快照（2026-12-24）

截至 `2026-12-24`，基于 `guide/src/verify.py`、`guide/src/routes.py`、`scripts/validate-references.js` 与仓库源码实测统计：

| 维度 | 当前实测数值 | 说明 |
| :--- | ---: | :--- |
| 路由表条目与规范路径 | 152 键 / 151 路径 | `guide` 与 `scenarios` 共用 `/scenarios/`；含 150 个公开页与 1 个隐藏页 `/recovery/` |
| 反馈草稿页 | 41 个 | 6 个场景 + 18 个风险 + 17 个行动页（`support-2` 紧急求助页不设反馈） |
| 指南章节与风险专题 | 3 章 / 18 专题 | `order` 共 21 个顺序阅读节点（`21 reading transitions`） |
| 场景与工具类型 | 6 场景 / 4 工具 | 6 个场景共生成 17 个常规行动页 + 1 个紧急求助页 |
| 测评对照卡片 | 13 项研究 | 覆盖 30 项指标、63 个模型/智能体版本 |
| 读者端证据库引用 | 112 条 | `docs/guide-maintenance.md` 仍记载 84 条（人工维护文档已滞后） |
| 上游研究台账 | 119 项 | `catalog.json` 中 `cited: 73`、`archived: 38`、`out_of_scope: 8` |
| 历史对照表缺口 | 1 项遗漏 | `guide/URL对照表.csv` 共 151 行，漏录 `bench-fida.html`（`/benchmarks/fida-bench/`） |

### 1.3 综合诊断矩阵（融合双轮架构评估）

| 评估维度 | 评分 | 核心结论 |
| :--- | :--- | :--- |
| (1) 修改单个指南章节篇目 | 3 / 5 | 叙事正文相对集中，但章名、短标题、排查选项与图谱导语分散，且含未渲染死字段 |
| (2) 修改单个风险点 | 3 / 5 | 结构化字段已具雏形，但存在冗余旧字段、单文件膨胀（1036 行）与测评/校验硬编码 |
| (3) 新增指南章节篇目 | 1 / 5 | “恰好 3 章”与“导读节 1:1 绑定风险点”被深度写死在 Python 与 CSS 中 |
| (4) 新增单个风险点 | 2 / 5 | 全站以数组下标 `0..17` 作外键，重排或中间插入会引发静默错位 |
| (5) 新增独立且关联风险点的内容 | 2 / 5 | 缺少通用实体注册与双向关系图，新增一类内容需侵入路由、导航与正文生成器 |
| (6) 新增其他内容 | 2.5–3 / 5 | 简单静态单页易拼装，但持续更新的内容栏目缺乏 Markdown + 通用配置支撑 |
| (7) 设计与样式解耦 | 2 / 5 | 6 层历史 CSS 叠层覆盖、HTML 在 Python 中拼接、选择器绑定中文文案与 DOM 顺序 |

### 1.4 已核实的技术债清单（供后续追溯）

以下 8 类问题均在 `2026-12-24` 源码审查与实测中确认，是本次重构直接针对的对象：

1. **数组位置充当外键（静默错位风险）**
   - `guide/src/content.py` 的 `cases` 关联风险列表与 `units` 第 8 列 `x`、`guide/src/build.py` 的 `focus_map` 与 `related([...])`、`guide/src/practice.py` 的回跳目标、`guide/src/reading.py` 的 `zip(g, options)` 与 `units[1][2]` 均直接使用整数下标 `0..17`；此外 `guide/assets/bench.js` 第 7 行使用 `id: c.key + '-' + i` 按顺序生成测评指标 ID，导致组合分享链接的 `metrics` 参数也隐式依赖顺序。
   - **隔离实验已验证**：在临时副本中仅交换前两个风险点顺序，执行构建与 Python 站点校验（`build.py` + `verify.py`）全部通过（150 页、112 引用、21 阅读跳转均绿），但风险排查项“删了姓名和电话，别人还能认出我吗？”已被静默指向 `secrets`（涉密红线）而非 `identity`。
2. **证据库反向引用关系统计存在 225 条未独立登记的渲染边**
   - `guide/src/evidence_lib.py` 的 `_used_by()` 仅扫描 `unit_docs` 并手工特判 `bench-op` 与 `about`，在全站实际渲染出引文的页面中，共有 **225 条** 页面—文献关系未被 `_used_by()` 独立收录：
     - `finish`（`/chapters/review/`）直接引用了 `[baumer]`（**1 条真实遗漏**）；
     - `build.py` 生成场景行动页时复用了 `unit_docs[focus_slug]['platform']` 及其内联引文，形成 **45 条**片段复用引用（涉及 20 条文献，如 `eu_ai_act`、`spc_2026`、`cac_genai_2023`、`cac_deepfake_2022` 各出现于 4 个行动页）；
     - 18 个风险配套证据页（`*-evidence`）渲染了 **179 条**与所属风险相同的出处引用（排除配套证据页后合计 46 条）。配套页本身是风险正文的延伸，但全量交叉校验必须为其定义明确的归属规则。
3. **同一实体字段分散与僵尸字段误导**
   - `content.py` 中 `units` 元组包含 8 列，其中第 4–7 列（`_r, _w, _a, _b`）在 `reading.py` 第 175 行解包后直接丢弃，正文实际已迁入 `knowledge.py`，但旧文案仍留存原处，极易误导人工或 AI 编辑。
   - 单个章节的元信息分散在 `brand.py`、`content.py`、`reading.py`、`stream_guides.py`、`practice.py`、`build.py` 与 `plates.py`。
4. **“3 章”与固定数量硬编码**
   - `routes.py`、`reading.py`（`range(3)`、`'一二三'[f]`、`if f < 2`、三元素内联列表）、`build.py`（`range(-1, 3)`）、`practice.py`（`'一二三'[f]`、`if f < 2`）、`plates.py`、`verify.py`（`len(units)==18 and len(order)==21`）以及 `home.css` / `field.css` 的 `:first-child` / `:nth-child(2)` / `:last-child` 均依赖固定 3 章结构。
5. **跨语言校验器直接用正则解析 Python 源码**
   - `scripts/validate-references.js` 通过正则匹配 `knowledge.py` 与 `evidence_meta.py` 的源码文本（例如依赖精确 4 空格缩进），一旦将风险与文献拆分为独立内容文件，现有校验脚本会立刻失效。
6. **上游研究台账对独立文章的潜在兼容性冲突**
   - `scripts/validate-references.js` 第 196 行要求 `cited` 状态的研究在 `reference/catalog.json` 中必须至少拥有 1 个 `guide_units` 条目。未来若新增一篇不直接关联风险专题的独立文章引用某项新研究，该门禁会阻止合规入库。
7. **呈现层与内容逻辑紧耦合**
   - 7 个 Python 模块直接拼接 HTML；`layout.py`（首页主图 `.replace('</div></div><div class="wrap scenes">', ...)`）与 `reading.py`（证据页标题 `.replace('>二、', '>')`）存在脆弱的字符串替换。
   - 6 个 CSS 文件按历史改版轮次层层覆盖（如 `.home .hero` 跨多个文件多次改写），且部分规则直接绑定中文类名（`.type-风险`、`.type-证据`、`.type-导读`、`.sev极高`、`[data-level="极高"]`）、具体页码（`[data-page="benchmarks"]`）与列数（`.cols-8`）。
   - `guide/assets/app.js` 硬编码搜索别名表 `topics`；`guide/assets/bench.js` 硬编码 Canvas 导出色板、副标题、预设模型与 `liu` 列宽特判。
   - 仓库中疑似保留了历史遗留资产（如 `vista.webp`、`scene-0..2.webp`、`land.svg`、未被首页使用的气泡样式与 6 个隐去图标），需先做全断点引用审计再决定清理。
8. **历史路由清单缺漏与双平台/离线兼容包袱**
   - `routes.py` 为全站路由同时维护目录型路径、根目录扁平 `.html` 副本（逐行正则重写相对路径）、`guide -> scenarios` 别名、隐藏页 `/recovery/` 与退役路径跳转，且与 `guide/URL对照表.csv` 存在 1 条脱节（漏了 `bench-fida.html`）。
   - 站点实际仅面向线上公开访问，已无需维持 `file://` 双击离线兼容与 GitHub Pages 部署工作流（`.github/workflows/deploy-pages.yml`）。

---

## 二、架构决策记录（ADR）

### ADR-1：保留 Python 静态生成，引入轻量生态工具

- **决策**：保留当前 Python 静态站点生成体系。在 **P2（内容模型迁移阶段）** 引入锁定版本的 `PyYAML`、`Jinja2` 与 `markdown`（写入 `requirements.txt`），随后在 **P5（模板层分离阶段）** 全面将页面渲染迁入 Jinja2 模板。
- **被排除的备选方案**：维持纯 Python 3.12 标准库零依赖（改用 TOML/JSON + 手写视图函数）。虽无需配置构建环境，但 JSON 缺少注释与多行书写体验、TOML 深层嵌套繁琐、手写 Markdown/模板拼装在长期内容增长下维护成本高。
- **部署门禁**：实施 P2 前必须先做一次 **Vercel 构建环境探针测试**，确认在 `vercel.json` 中通过 `python3 -m venv` 安装 `requirements.txt` 稳定可用，并同步配置 `.github/workflows/` CI 环境。

### ADR-2：解耦“指南编排”与“风险知识库”，确立静态站单主线约束

- **决策**：明确划分四大领域，解除“章 → 导读节 → 风险专题”之间的 1:1 强绑定：

```mermaid
flowchart TB
    subgraph G["一、指南出版体系 (Guide)"]
        G1["全书编排 (book.yaml)"]
        G2["章节 (chapters)"]
        G3["独立篇目 (articles / beats)"]
        G4["练习与回顾"]
        G1 --> G2 --> G3
        G2 --> G4
    end

    subgraph K["二、风险知识体系 (Risk KB)"]
        K1["风险专题 (risks)"]
        K2["风险机制与应对"]
        K3["责任边界"]
        K1 --- K2
        K1 --- K3
    end

    subgraph C["三、独立关联内容"]
        C1["生活场景 (scenarios)"]
        C2["工具清单 (tools)"]
        C3["测评对照 (benchmarks)"]
        C4["未来按需栏目 (cases / methods)"]
    end

    subgraph E["四、研究与证据体系"]
        E1["上游台账 (reference/catalog.json)"]
        E2["读者端证据库 (evidence)"]
        E1 --> E2
    end

    G3 <--> K1
    G3 <--> C1
    K1 <--> C1
    K1 <--> C2
    K1 <--> C3
    K1 <--> C4
    K1 --> E2
    G3 --> E2
    C1 --> E2
    C3 --> E2
    C4 --> E2
```

- **静态站单主线约束（关键补充）**：
  - 在**知识关系层**，任意章节、导读节点、独立文章或场景都可以 M:N 引用任意数量的风险专题，一个风险也可暂时只入风险图谱、不进入导读主线。
  - 在**全书顺序翻页流**（`book.yaml` 的 `reading_order`）中，**每个页面节点最多只允许出现一次**，由构建校验器强制拦截重复入队。由此保证每个静态 HTML 页面的“上一页 / 下一页 / 阅读进度 / 所属章节返回”始终唯一且无歧义；其他章节交叉提及该风险时通过关联卡片或正文内链跳转，不抢占其顺序翻页位置。
  - **单风险正文自洽约束**：每个风险专题的正文保持独立自洽，不在风险正文之间硬编码依赖前后顺序的过渡句或顺序跳转，跨条目叙事过渡统一留给章节导读（`beats`）与关系图承担。

### ADR-3：内容目录“按需生长”，底层机制先行通用化

- **决策**：不在正式内容区提前创建空的 `cases/`、`methods/`、`articles/` 目录；先把以下四项通用机制落在现有实体上：
  1. **统一内容实体信封（Common Entity Envelope）**：加载后对外暴露一致接口（`id`, `type`, `title`, `summary`, `status`, `canonical_path`, `relations`, `search_aliases`, `payload`）。
  2. **声明式内容类型注册表（Content Type Registry）**：集中声明每种内容类型的目录位置、校验模型、默认路径规则、派生页面规则、模板名与关联区渲染规则。
  3. **统一双向关系图（Relation Graph）**：构建期统一解析声明关系并生成正反向索引。
  4. **夹具扩展性测试（Fixture Test）**：在测试套件中通过临时测试夹具验证“仅新增数据与注册项，无需修改核心生成代码即可完成页面生成、双向挂链、搜索入库与引文回链”。

### ADR-4：单平台 Vercel 托管 + 规范根路径 + 冻结 301 重定向

- **决策**：线上仅使用 **Vercel** 承载 `https://rai.putongren.org/`，不再部署 GitHub Pages，也不再支持 `file://` 本地双击离线浏览与子目录打包部署。
- **被排除的备选方案**：① 全量生成扁平 `.html` 正文副本 + directory 页面（产物翻倍、全局命名空间拥堵）；② 冻结旧 `.html` 生成静态 JS 跳转页并保留 `file://` 相对路径计算（在仅用 Vercel 托管的前提下仍平白保留 `../../` 路径计算与客户端补丁）。
- **具体举措**：
  - 全站统一使用清晰根路径（`/risks/privacy/memory/`、`/assets/css/tokens.css`），移除 `routes.py` 的正则重写、`data-root` 及 `app.js` / `bench.js` 的 `file:` 兼容代码；
  - 在 P0 阶段直接从当前实际运行的 `routes.paths` 与 `retired` 导出完整冻结清单 `guide/migrations/legacy-routes.json`（补齐 CSV 遗漏的 `bench-fida.html`、别名 `guide.html` 及退役旧路径），在 **P4** 独立阶段将其编译为 `vercel.json` 的原生 HTTP **301 `redirects`**；
  - 将 `.github/workflows/deploy-pages.yml` 改造为纯 CI 校验工作流（仅运行 `npm run build && npm test`）；
  - 本地开发统一通过 `npm run serve` 预览，并让 `scripts/serve.js` 读取 `legacy-routes.json` 以在本地验证 301 跳转及查询参数/锚点保留行为。

### ADR-5：引文三分类溯源与证据库主列表展示策略

- **决策**：在关系图中对每条页面引文记录明确归属模型：
  ```yaml
  source_page: upload-0         # 实际渲染该引文的页面 ID
  owner_entity: risk:identity   # 知识层面归属的实体（跨类型引用格式 type:id）
  reference: cn_pipl            # 引用的文献键
  origin: transcluded           # direct | transcluded | companion
  ```
  - `direct`（一手直接引用）：页面自身正文/结构化字段直接引用的文献（如风险专题、导读章节、独立文章、测评卡片、`about`、`finish -> baumer`）。
  - `transcluded`（片段复用引用）：场景行动页复用所属风险 `platform` 段落时带入的引文。
  - `companion`（配套证据页引用）：风险配套页面 `*-evidence` 展示所属风险的引文。
- **展示与校验规则**：
  - `/evidence/` 页面底部的「指南引用处」**默认只展示 `direct` 一手引用页**（`companion` 向上归并至所属风险，`transcluded` 不平铺刷屏，避免 `eu_ai_act` 等条目的反链区被 4 个重复行动页淹没）。
  - 三类来源**全部进入关系图并参与构建期交叉核验**，确保无断链、无未登记引用。

### ADR-6：字段归属边界与正交状态模型

- **正交状态设计（避免状态字段冗余冲突）**：
  - **实体固有生命周期**由实体自身的 `status` 字段唯一控制：`public`（生成规范页面 + 入搜索 + 入 sitemap）、`unlisted`（生成规范页面 + `noindex` + 不入搜索与 sitemap，如 `/recovery/`）、`draft`（不生成输出）、`retired`（不生成正文页，由迁移清单接管 301）。
  - **是否进入全书顺序阅读主线**不由实体状态决定，而**唯一由 `book.yaml` 的 `reading_order` 编排决定**。一个 `status: public` 的风险若未列入 `reading_order`，它天然表现为“公开可访问、入图谱与搜索、但不占用顺序翻页流”，无任何双源冲突。
- **严格统一的字段归属与命名表**（以下命名与第三节示例完全一致）：

| 信息类别 | 唯一归属方 | 规范字段名 |
| :--- | :--- | :--- |
| 实体身份、状态与路径 | 各自实体文件 | `id`、`type`、`status`、`canonical_path` |
| 风险事实正文、机制、对策、引用、别名与可选元模型预留 | 风险实体 (`risks/<id>.yaml`) | `level`、`context`、`defense_mode`、`references`、`related_risks`、`search_aliases`、`mechanism_diagram`；可选扩展槽位 `meta_axes`（五轴元数据）与 `rating_profile`（轴 4 四维底座与可证伪条件）；正文须保持单条目独立自洽 |
| 章节叙事节点、短标题、导语、练习 | 章节实体 (`chapters/<id>.yaml`) | `beats`（含独立 `id`、`short_title`、`related_risks`）、`practice` |
| 风险排查问句与目标风险 | 排查配置 (`explore.yaml`) | `groups`（含 `fear`、`hint`、`options[].question`、`options[].target_risk`） |
| 场景选项、行动建议与聚焦风险 | 场景实体 (`scenarios/<id>.yaml`) | `choices`、`focus_risk`、`related_risks`、`product_id` |
| 章节排列与主线顺序 | 指南编排 (`book.yaml`) | `chapters`、`reading_order`（条目格式 `type:id`） |

### ADR-7：四层质量门禁与非公开构建清单

- **决策**：建立四层校验体系，淘汰跨语言正则解析源码：
  1. **内容结构完整性**：动态 Schema 与必填约束校验（删除 `len(units) == 18` 等固定规模断言）。
  2. **四项精确的渲染交叉核验**（代替笼统的“声明 == 渲染”）：
     - `预期正文引用集合 == 实际渲染正文引用集合`（覆盖 `direct` / `transcluded` / `companion`）；
     - `预期证据库公开回链集合 == 实际 /evidence/ 回链集合`（仅 `direct`）；
     - `预期关联卡片集合 == 实际页面关联区块链接集合`；
     - `全站页面内部链接集合 ⊆ 有效规范路由与有效页内锚点集合`。
  3. **研究数据准确度回归**：保留经过核实的测评具体数值与版本归属断言（如 `GPT-4 == '24%'`、`Claude Opus 5.5` 漏报率等）。
  4. **编辑与安全红线回归**：保留危急页面不推荐进阶工具插件、术语边界等安全断言。
- **构建清单接口**：构建结束后在非公开缓存目录 `.build/site-manifest.json`（已加入 `.gitignore`，不进入 `site/` 发布）输出全量实体、引文来源与源码内容指纹（SHA-256）；`scripts/validate-references.js` 读取该清单并在启动时核对源码指纹，若清单过期或缺失则直接报错失败。
- **双层重排测试**：同时保留“模型级重排测试”和“完整构建级重排测试”（临时打乱内容加载顺序并运行完整构建，验证排查选项、场景跳转与关联关系 HTML 输出不变，并将 `identity` / `secrets` 互换作为永久回归用例）。

### ADR-8：稳定身份与公开地址生命周期

- **决策**：
  - 实体 `id` 在所属 `type` 内全局唯一；跨类型引用统一写作 `type:id`（如 `risk:memory`、`article:reading-papers`）。
  - 实体显式声明 `canonical_path`（或由初始分类推导后显式冻结），**标题修改、主题/分类重划均不自动改变已公开的 `canonical_path`**；确实需要改址或退役的实体必须在 `legacy-routes.json` 登记 301 映射，且已退役 `id` 不可被新实体随意复用。
  - **测评指标稳定 ID**：在 P0 冻结现有 30 项测评指标的稳定 ID（格式为 `<study_key>.<metric_slug>`，并在前端兼容解析旧版 `<study_key>-<index>` 参数），防止增补或调整指标顺序导致历史分享链接的 `?metrics=` 参数失效。

### ADR-9：内容实体与派生页面分离（薄层派生）

- **决策**：明确区分三个概念对象：`Entity`（知识实体）、`Page`（可访问路由与 HTML 产出）、`Relation`（知识与引用关系）。
- **实现克制**：不要求在每个内容文件里手写冗余的 `pages` 列表；由内容类型注册表根据实体声明统一派生页面（例如 `risk` 实体由注册表固定派生 `primary` 正文页与 `evidence` 配套证据页，公开状态实体按配置派生 `feedback` 草稿页），并将所有派生页面纳入统一路由与引文交叉核验。

### ADR-10：双格式内容源边界与严格加载规则

- **决策**：内容源只采用 **YAML** 与 **Markdown（含 YAML Frontmatter）** 两种人工编辑格式（JSON 仅用于构建产物 `bench-data.js`、`site-manifest.json` 与迁移快照 `legacy-routes.json`）：
  - **YAML**：`book.yaml`、`explore.yaml`、章节结构、风险结构化条目、场景、工具、测评数据、证据元数据；
  - **Markdown + Frontmatter**：独立指南文章、普通单页（`about` / `scope` / `recovery` 等）及未来新增的自由叙事类栏目（如案例）。
- **严格校验**：加载器必须**禁止 YAML 重复键**、**对未在 Schema 声明的未知字段直接报错**（防止拼写错误静默被忽略），并明确行内引文解析规则：仅正文文本中的 `[ref_key]` 触发引文替换，代码块（`` `...` `` / ```` ```...``` ````）中的方括号不解析；内容源文件原则上不内嵌裸 HTML（特定组件通过结构化字段或模板渲染）。

### ADR-11：上游研究台账（`reference/catalog.json`）对非风险实体的兼容

- **决策**：保留 `reference/`（四类研究/标准）与 `guide/content/evidence/`（六类读者端出处）之间的双层边界及人工入库审批门禁；同时扩展 `catalog.json` 的 `guide_integration` 语义：
  - 向下兼容现有的 `guide_units`（风险 `slug` 数组）；
  - 新增可选字段 `cited_entities`（支持 `chapter:privacy`、`article:reading-papers`、`benchmark:wal` 等 `type:id` 引用）；
  - 修改 `scripts/validate-references.js`：当 `guide_integration.status == "cited"` 时，要求 `site_keys >= 1` 且 **`(guide_units ∪ cited_entities)` 至少包含 1 个在 `site-manifest.json` 中真实引用了该文献的有效实体**，从而允许独立文章直接引用新研究而无需伪造风险关联；同时为 `catalog.json` 增加可选字段 `alt_ids`（记录预印本 ID 与正式发表 DOI 映射的唯一字符串数组）的格式校验。

---

## 三、目标架构、数据模型与目录蓝图

### 3.1 五层静态生成架构

```mermaid
flowchart TB
    L1["1. 内容源层 (YAML + Markdown)"]
    L2["2. 模型与校验层 (Schema / 严格加载)"]
    L3["3. 实体、页面与关系层 (Entity / Page / Relation)"]
    L4["4. 模板与呈现层 (Jinja2 + 5层CSS + JS配置)"]
    L5["5. 构建、门禁与部署层 (site + manifest + Vercel 301)"]

    L1 --> L2 --> L3 --> L4 --> L5
    R["reference/catalog.json"] -. "双向门禁 (.build/site-manifest.json)" .-> L5
    D["DESIGN.md"] -. "单一视觉变量约束" .-> L4
```

### 3.2 目标目录结构（按需生长）

首期只迁移仓库中**真实已存在**的内容；未来新增 `articles/`、`cases/`、`methods/` 时，只需在注册表加一条配置并在 `guide/content/` 建对应目录即可：

```text
guide/
├── content/                         # 纯编辑内容源（YAML + Markdown）
│   ├── book.yaml                    # 全书主线编排、导航组与阅读顺序
│   ├── explore.yaml                 # 按风险排查入口配置
│   ├── chapters/                    # 章节导读与练习（privacy.yaml / judgment.yaml / control.yaml）
│   ├── risks/                       # 风险知识库（一风险一文件，如 memory.yaml）
│   ├── scenarios/                   # 生活场景与行动分支（upload.yaml 等）
│   ├── tools/                       # 工具检查档案与自测维度（chat.yaml / default-watch.yaml）
│   ├── benchmarks/                  # 13 项测评数据与稳定指标 ID 映射
│   ├── evidence/                    # 读者端证据库条目与分类元数据
│   └── pages/                       # 独立单页与隐藏页（Markdown + Frontmatter：about/scope/recovery 等）
│
├── migrations/
│   └── legacy-routes.json           # 从旧路由系统冻结导出的完整 301 重定向清单
│
├── templates/                       # Jinja2 页面与组件模板（P5 落地）
│   ├── base.html
│   ├── home.html / chapter.html / risk.html / scenario.html / evidence.html / benchmarks.html / page.html
│   └── components/                  # summary / mechanism / evidence_card / flip / citation / row 等宏组件
│
├── assets/                          # 前端静态资源（输出至 site/assets/）
│   ├── css/                         # tokens.css / base.css / layout.css / components.css / pages/
│   ├── js/                          # app.js / bench.js（读取构建期导出的配置 JSON）
│   └── art/                         # 经引用审计确认的 SVG/WebP 插画
│
└── src/                             # Python 构建与校验内核
    ├── build.py                     # 管线编排入口
    ├── registry.py                  # 内容类型注册表、公共实体信封与派生页面规则
    ├── loader.py                    # 严格 YAML / Markdown 加载与 Schema 校验
    ├── relations.py                 # 双向关系图与三来源引文索引
    ├── routes.py                    # 规范路由、Vercel 301 生成、sitemap/robots
    ├── search.py                    # 搜索索引与别名导出
    └── verify.py                    # 四层校验、双层重排测试与安全红线回归

.build/                              # [gitignored] 非公开构建缓存
└── site-manifest.json               # 供 validate-references.js 读取的带指纹校验清单
```

### 3.3 统一规范的内容模型示例（字段命名全库一致）

**1) `guide/content/book.yaml`（唯一控制全书阅读主线与导航）**
```yaml
title: 人机分寸指北
subtitle: 安全、负责任地使用 AI
navigation:
  primary: [contents, scenarios, atlas]
  resources: [products, benchmarks, evidence]
chapters:
  - id: privacy
    reading_order:
      - chapter:privacy
      - risk:identity
      - risk:secrets
      - risk:retention
      - risk:memory
      - risk:local-cloud
      - practice:privacy-check
  - id: judgment
    reading_order: [...]
  - id: control
    reading_order: [...]
```

**2) `guide/content/chapters/privacy.yaml`（章节导读节点拥有独立 `id`）**
```yaml
id: privacy
type: chapter
status: public
canonical_path: /chapters/privacy/
title: 信息的分寸
question: 该让 AI 知道多少？
stream_name: 数据与隐私
accent: privacy
reading_minutes: 4
illustration: step-1.svg
beats:
  - id: memory-after-conversation
    short_title: 记忆管理
    kicker: 04 / 几天后，另一场完全无关的对话
    title: 为什么新开的窗口，还记得你上个月提过的私事？
    related_risks: [memory]
    scene: ...
    insight: ...
    move: ...
```

**3) `guide/content/explore.yaml`（排查问句显式指向 `target_risk`）**
```yaml
groups:
  - id: concern-1
    canonical_path: /explore/privacy/
    theme: privacy
    fear: 我担心隐私与机密泄露
    hint: 匿名再识别、涉密禁区、留存删除、自动记忆、本地与云端边界
    options:
      - question: 删了姓名和电话，别人还能认出我吗？
        target_risk: identity
      - question: 为什么新开对话还记得我以前提过的私事？
        target_risk: memory
```

**4) `guide/content/risks/memory.yaml`（风险核心事实，不含导读/排查文案）**
```yaml
id: memory
type: risk
status: public
canonical_path: /risks/privacy/memory/
theme: privacy
title: 为什么新对话还记得旧事？
level: high
context: 跨会话对话、共用屏幕演示、连续咨询敏感问题
defense_mode:
  kind: limit
  label: 切无记忆模式，并去设置逐条删
summary: ...
control: ...
first: ...
mechanism_diagram: memory-retention
search_aliases: [记忆, 个性化]
references: [mem, claude_priv, gemini_priv]
related_risks: [retention]
# 以下两个字段在 P2 等价迁移期保持可选（无需立即补全），为后续元框架升级预留 Schema 槽位：
# meta_axes:
#   primary_domain: privacy
#   secondary_domains: [agency]
#   trigger_carriers: [product.default_config, product.memory]
#   interaction_moments: [M1, M4]
#   primary_actors: [platform, user]
# rating_profile:
#   severity: high
#   reversibility: medium
#   default_exposure: high
#   controllability: medium
#   capability_threshold: false
#   falsification_criteria: ""
```

**5) 未来按需新增的独立 Markdown 文章示例（`articles/reading-papers-with-ai.md`）**
```markdown
---
id: reading-papers-with-ai
type: article
status: public
canonical_path: /articles/reading-papers-with-ai/
title: 如何使用 AI 阅读一篇学术论文
related_risks: [sources, long-context, dependence]
references: [wal, lost_middle, shaw]
search_aliases: [读论文, 文献阅读]
---

正文内容使用标准 Markdown，引文通过 `[wal]` 标记……
```

### 3.4 关系图与四项交叉验证管线

```mermaid
flowchart LR
    Src["内容源 (YAML + Markdown)"] --> Parse["严格解析实体与显式声明关系"]
    Parse --> Graph["统一关系图 (含 direct / transcluded / companion)"]
    Graph --> RenderBody["渲染正文页 & 关联卡片"]
    Graph --> RenderEv["渲染证据库回链 (仅 direct)"]
    Graph --> EmitMan["输出 .build/site-manifest.json"]
    RenderBody --> Verify["四项精确交叉校验"]
    RenderEv --> Verify
    EmitMan --> Verify
```

### 3.5 五层视觉架构与弹性规则

1. **视觉五层正交结构**：`Design Tokens (tokens.css)` → `Base (基础排版与表单)` → `Layout (版心与栅格)` → `Components (摘要卡/证据卡/机制图/清单/表格)` → `Page Templates (首页/章节/风险/文章/场景/测评)`。
2. **单一视觉变量源同步**：以 `tokens.json`（或从 `tokens.css` 唯一提取源）在构建期同时产出 CSS 变量文件与供 `bench.js` Canvas 导出使用的主题配置 JSON，杜绝 CSS 与 JS 各自维护两套色板。
3. **语义属性驱动**：使用 `data-kind`、`data-severity`、`data-layout`、`data-accent` 替代中文类名（`.type-风险`、`.sev极高`）、页码选择器（`[data-page="..."]`）与位置选择器（`:nth-child`）。
4. **组件内容压力测试基线**：P6 视觉验收除对照现有页面外，必须检查多规模内容下的布局稳定性（如 2/4/6 章节的首页网格、2/12 节点的导读路线、0/8/20 项关联的风险页、3/8/12 列的测评表格、超长标题与多端视口断点）。

---

## 四、分阶段实施方案（P0–P7）

每阶段保持粒度可控，均可**独立构建、独立测试、独立提交和回退**：

| 阶段 | 核心定位 | 关键交付与验收门禁 |
| :--- | :--- | :--- |
| **P0** | **基线固化与清单冻结** | 导出 `guide/migrations/legacy-routes.json`（覆盖全部 152 键及 `retired`）；冻结 30 项测评指标稳定 ID；固化路由、引文、测评矩阵与关键页面截图基线 |
| **P1** | **关联可靠性止血（零依赖合入 `main`）** | 全站整数下标改 `slug`；删除 `content.py` 4 列僵尸字段；建立三来源引文图并修复 `finish -> baumer`；产出 `.build/site-manifest.json` 并改造 `validate-references.js`；加入双层重排测试。验收标准：**除已登记 `approved_changes`（如 `finish -> baumer` 回链）外，无任何非预期输出差异** |
| **P2** | **环境探针、内容拆分与指南/风险解耦** | 先行完成 Vercel `venv` 构建探针；引入 `requirements.txt`；将章节、排查、风险、场景、工具、测评、证据、单页迁入 `guide/content/`（在 `risks/*.yaml` 预留可选 `meta_axes` / `rating_profile` 槽位并落实单风险正文自洽约束）；上线 `book.yaml` 单主线编排与 `catalog.json` 非风险实体（`cited_entities`）及可选 `alt_ids` 兼容。验收：**在临时测试副本中，不改 Python 代码同时跑通“新增第 4 章”和“新增仅入库不入主线的独立风险”** |
| **P3** | **实体注册表、通用关系图与精细校验** | 启用通用 `Entity / Page / Relation` 内核与内容类型注册表；落地四项精确交叉校验公式；实现搜索与导航全数据驱动 |
| **P4** | **Vercel 单平台路由与托管范围切换** | 全站切至根路径；停止生成 150 个扁平 `.html` 副本；移除 `file://` 兼容与正则重写；`legacy-routes.json` 编译为 `vercel.json` 301；`.github/workflows/deploy-pages.yml` 改为纯 CI；更新 `scripts/serve.js`。验收：**在 Vercel Preview 实测旧 `.html`、退役路径与带查询/锚点链接全部正确 301 跳转** |
| **P5** | **Jinja2 模板层完全分离** | 将所有 HTML 输出迁入 `guide/templates/` 与宏组件；彻底移除 Python 模块中的 HTML 字符串拼接与 `.replace()` 手术 |
| **P6** | **视觉系统与前端配置解耦** | 整理五层 CSS 与单一变量同步机制；切换为语义 `data-*` 属性；`app.js` 与 `bench.js` 改读构建期导出配置；经全断点审计后清理确认无用的遗留资产；跑通组件内容压力测试 |
| **P7** | **全场景扩展性验收与文档同步** | 用测试夹具一次性验证 6 大内容变更/增长场景全部零核心代码改动通过；同步更新 `docs/guide-maintenance.md`、`DESIGN.md`、`AGENTS.md`、`docs/README.md`，并用脚本核验文档中的路径、命令与实测统计数字 |

---

## 五、迁移约束与最终验收标准

### 5.1 不可妥协的红线约束

1. **公开 URL 与历史书签连续性**：现有全部规范路径保持不变；`legacy-routes.json` 中所有旧 `.html` 与退役路径在 Vercel 上 100% 返回预期 301 重定向；历史测评组合分享链接的 `metrics` 参数向后兼容。
2. **上下游文献门禁完整保留**：`reference/catalog.json` 与读者端 `evidence` 的双层双向校验及人工审批机制只能增强，不能弱化。
3. **差分验收与体验稳定**：P1–P5 期间以结构迁移为主，每次交付严格对照 P0 基线与已审批的 `approved_changes` 清单，不将主动视觉改版混入结构重构。
4. **安全与实证测试不回退**：所有研究具体数值回归和危急场景安全红线断言全程保留。

### 5.2 重构完成后的维护体验目标

| 日常编辑 / 扩展操作 | 重构后只需修改 |
| :--- | :--- |
| 修改某个指南章节或调整阅读顺序 | 对应的章节 YAML 或 `book.yaml` |
| 修改某个风险点正文或机制 | 对应的风险 YAML 文件 |
| 新增第 4 章或调整章节总数 | 新增章节 YAML + 在 `book.yaml` 登记（无需改 Python / CSS） |
| 新增第 19 个风险点或调整排列顺序 | 新增风险 YAML + 按需在章节/排查/编排引用 `slug`（零下标错位） |
| 新增“案例库”等独立且关联风险的栏目 | 注册表加 1 条配置 + 1 个 Jinja2 模板 + 新增 Markdown/YAML 文件 |
| 新增普通说明或研究解读单页 | 1 个 Markdown 文件（含 Frontmatter） |
| 调整全站配色、字体或版心布局 | 单一设计变量源或对应组件模板 |

---

## 六、实施完成记录（2026-12-24）

P0–P7 全部阶段已按本方案分阶段完成并通过自动化验收：

- **P0–P1**：冻结 190 条历史重定向与 30 项稳定测评指标 ID；全站改用稳定 `slug` 外键、清理冗余旧字段，建立 `direct / transcluded / companion` 三来源引文图并产出 `.build/site-manifest.json`。
- **P2–P3**：完成 YAML + Markdown 单一内容源拆分、指南 `book.yaml` 单主线与风险知识解耦、通用实体注册表与正反向关系索引；`test-reorder.py`、`test-p2-extensibility.py`、`test-p3-registry.py` 全部纳入 `npm test`。
- **P4–P5**：切换为 Vercel 单平台 clean root-relative URL 与 190 条服务器端 301 重定向（`.github/workflows/deploy-pages.yml` 改为纯 CI 校验）；完成 `guide/templates/`（Jinja2）模板分离并移除 Python 内联 HTML 拼接。
- **P6–P7**：建立 `guide/content/tokens.json` -> `css/tokens.css` + `bench-config.js` 单一设计变量源与五层 CSS（基于语义 `data-*` 属性）、清理确认失效资产；落地 6 大场景零代码扩展验收（`scripts/test-p7-acceptance.py`）并同步维护文档，全量验证 `npm run build && npm test` 与 P0/P6 差分基线均通过（0 未批准差异）。
