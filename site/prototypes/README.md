# 探索性视觉与概念原型目录 (`site/prototypes/`)

本目录存放用于验证交互手感与出版物视觉方向的概念原型页面，已从 `site/` 生产根目录剥离。所有局部资产与跨页相对路径均已调整为 `../`，在本地运行 `npm run serve` 后仍可完整访问与加载真实数据。

---

## 原型清单与设计决策吸收表

| 原型文件 | 本地预览地址 (`npm run serve`) | 实验目的 | v3.0 已吸收采纳的设计 | 明确舍弃 / 不采纳的部分 |
| :--- | :--- | :--- | :--- | :--- |
| **[publication-preview.html](./publication-preview.html)** | `http://localhost:3000/prototypes/publication-preview.html` | 验证 `publication-modes.css` 的「三层出版物架构 + 五种阅读模态 + 真实数据驱动」在统一母品牌壳下的共生效果 | 1. 三层设计系统（不可动摇母品牌壳 + 共享实体语汇 + 4 旋钮受控模态）<br>2. `dossier` 堆叠分布条（18/13/4 零技能红线）与 `catalog` 反向判例关联<br>3. 右侧边注槽 + 统一原生 `<dialog closedby="any">` | 临时预览页顶部仅用于对比演示的浮动模态/画布切换器（正式站由全局配置决定，不对外暴露切换控件） |
| **[publication-v2.html](./publication-v2.html)** | `http://localhost:3000/prototypes/publication-v2.html` | 将「Default 显影、三系统认知防滑坡、覆盖度审计、CN-AI Default Watch」与暖纸出版专刊美学整合 | 1. 暖纸出版画布备选方案 `data-canvas="warm"`（`#faf8f5` / `#101216`）与 `Noto Serif SC` 刊头拉引排版<br>2. 场景显影剧场 + 31×44 盲区结构可视化 + 产品默认体检预览样式<br>3. 保持 `putongren.org` 品牌紫 `#5e40e0` 作为唯一主交互色 | 单个 3500 行单文件内联全站内容的巨石结构（正式工程按职责拆分为独立数据驱动页面与共享样式层） |
| **[guide-concept.html](./guide-concept.html)** | `http://localhost:3000/prototypes/guide-concept.html` | 探索「公民自卫读本」的轻量化叙事节奏与非技术读者零代码入口 | 1. **“4 个默认开关拨回”**开篇体检设计<br>2. **“把控制权递出去的 6 个交接时刻”**叙事弧线<br>3. **“5 个日常身份习惯”**与可打印/随身携带的**“人机自卫一页随身卡（网页端零代码平替）”** | Risograph 双色专色系统（朱红 `#c8341c` + 钴蓝 `#1d4ed8`）替代品牌紫 `#5e40e0` 的视觉实验（违背 Layer 1 单一品牌主色不变量，会导致与 `putongren.org` 割裂） |

---

## 关联正式规范

- 视觉与交互收敛原则：[docs/spec/03-visual-and-interaction-system.md](../../docs/spec/03-visual-and-interaction-system.md)
- 叙事结构与内容策略：[docs/spec/01-content-and-theory-strategy.md](../../docs/spec/01-content-and-theory-strategy.md)
- 正式页面目录说明：[site/default-check.html](../default-check.html) 与 [site/methodology.html](../methodology.html) 已脱离概念实验期，留驻 `site/` 根目录作为 v3.0 Phase 1 正式并网候选页。
