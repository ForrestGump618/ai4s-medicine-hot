# AI4S Medicine · 医研脉搏

> 从分子机制，到患者结局。追踪 AI 驱动的医学新证据。

**在线地址（GitHub Pages）**：<https://forrestgump618.github.io/ai4s-medicine-hot/>  
**代码仓库**：<https://github.com/ForrestGump618/ai4s-medicine-hot>

一个参考 AIHOT「多源采集 → 筛选评分 → 热点/日报 → 公开出口」思路、面向 AI for Science · 医学与临床研究的静态研究雷达。**方向体系不是照搬参考材料：已重组为 4 个主题域 × 3 个方向，合并重叠主题并新增“生物医学智能体与实验室自动化”“医疗 AI 治理、安全与公平”。** 前端为 iOS 风格的原生 Web App（磨砂玻璃、圆角卡片、深浅色、移动端底部 Tab Bar、可安装到桌面），后端为 Python 规则管线 + GitHub Actions 定时刷新 + GitHub Pages。**不需要服务器常开、数据库或大模型 API Key。**

![桌面端预览](docs/assets/home-desktop.png)

<p><img src="docs/assets/home-mobile.png" width="300" alt="移动端预览"></p>

## 已实现什么

- **8 个公开信源 / 7 类数据库与期刊**：PubMed、ClinicalTrials.gov、medRxiv、bioRxiv、arXiv、Nature Medicine、Nature Biotechnology、npj Digital Medicine 官方 RSS。
- **重组的 12 个研究方向、4 个主题域**：以所给医学导读为素材，按临床问题重组为“发现与转化 / 诊断与监测 / 精准医疗与临床研究 / 临床智能与健康系统”四个主题域，每域 3 个方向；详见 [docs/taxonomy-rationale.md](docs/taxonomy-rationale.md)。
- **规则化精选**：AI 相关性门槛、方向分类、证据线索评分、新鲜度、预印本与在研试验单独标记；编辑部评论/通讯不进入精选。
- **跨源合并**：同一 DOI、PMID、arXiv 标识或规范化标题合并，保留全部来源列表，用于跨源印证加成。
- **AI4S 热度榜**：以证据线索、主题相关性、跨源加成和 24 小时半衰期新鲜度计算；只在通过相关性门槛的记录中排序，明确不等同于引用量、影响因子或社交媒体讨论量。
- **每日简报**：自动生成当日新增、方向活跃度、3 条跨方向领读与延展记录；新增不足时回看近 72 小时且明确不计入今日新增。旧日报按日期归档。
- **iOS 风格前端（二次精修）**：桌面侧栏 + 移动端悬浮 Tab Bar、近不透明磨砂导航与底部渐隐遮罩、圆角大卡片、桌面编辑式精选主卡、移动端横向 Snap 卡片、深色模式、PWA manifest、离线回退 Service Worker；更大的触控目标、语义化按钮/链接、焦点陷阱、`reduced-motion`，axe-core 4.10.3 多路由 WCAG A/AA 扫描已通过（16 个桌面/移动视图）。
- **完整阅读体验**：首页精选轮播、全部动态筛选排序、按层/方向浏览、热点榜、日报日期切换、文章详情与摘要原文、规则生成的阅读提示、原文结论句摘录、相关记录。
- **检索与收藏**：`⌘/Ctrl + K` 或 `/` 打开 Spotlight 式即时搜索（标题、摘要、方向、期刊、作者、方法）；收藏保存在当前浏览器 localStorage，不上传。
- **面向 Agent 的开放出口**：静态 JSON、RSS、分方向 RSS、`llms.txt`、日报归档；无需 API Key，无跨域依赖。
- **长期运行**：GitHub Actions 每 3 小时尝试刷新并部署 Pages；保留小状态与日报归档，提交心跳保持仓库活跃。部分源失败时仍发布并显示降级状态；全部源失败时不覆盖上次成功站点。

## 对 AIHOT 的实现分析

完整分析见 [docs/aihot-analysis.md](docs/aihot-analysis.md)。核心结论：

1. **线上站** `https://aihot.news` 是中文 AI 资讯精选站，对外提供 SSR 页面、精选/全部/热点/日报/周榜、RSS、`/api/v1/*`、Agent Markdown、`/llms.txt` 与模型榜等。`/api/health` 返回 `{"ok":true,"db":"ok",...}`。接口以 `2.0.0` 标注；RSS 与 API 要求压缩，未带 `Accept-Encoding` 会返回 `406`；`robots.txt` 与 Agent 文档声明了限流策略（约 150 次/小时/IP）。
2. **开源仓库** `KKKKhazix/AIHOT`（MIT，代码可用；名称与 Logo 不在许可范围）声明与线上使用同一引擎，但**不含线上私有信源名单与运营数据**，只带 18 个公开 RSS 示例源。本次分析基于 2026-12-15 的 `main` 快照（`34f6e90`）。
3. **技术栈**为 Node.js 24、TypeScript、React Router 8（SSR）、Fastify、PostgreSQL 17、pg-boss、Tailwind CSS、Docker Compose。
4. **运行形态**为 API / Worker / Web 三进程：Web 只通过 HTTP 读 API；API 读统一发布层；Worker 负责采集、模型任务、归组、热度、日报、告警与清理。付费模型、X、Jina 等调用有回执与预算熔断。
5. **内容流程**：六类信源 → 判重/正文提取 → 预筛 → 两次独立评分 → 中文标题摘要/结构化 → 向量或文本召回 + 模型事件归组 → 独立来源去重、48 小时窗口、24 小时半衰期的热度 → 日报/周报/月报 → 网页、RSS、API、MCP、Agent Markdown、sitemap 等出口。
6. **为什么这里没有直接运行上游**：`ub` 上没有 Node、无 Docker socket 权限且没有可用的模型 API Key；直接照搬会得到一个需要运维数据库、模型费用与三个进程的空站点。经确认改为 **GitHub Pages 静态部署**后，用同一套架构原则做了轻量化重写。

## 与 AIHOT 的对应关系

| AIHOT 的机制 | AI4S Medicine 的实现 | 差异与边界 |
|---|---|---|
| 多源采集（RSS/网页/JSON/X/公众号/外部推送） | PubMed、ClinicalTrials.gov、medRxiv、bioRxiv、arXiv、Nature 系列官方 RSS | 只采集公开学术元数据，不含 X/公众号/付费源；有界窗口 |
| 预筛 + 两次 LLM 评分 | 规则相关性门槛 + 可解释编辑评分（相关 0.50 / 证据 0.32 / 新鲜 0.18） | **不调用大模型**；分数不是同行评议或权威排名 |
| 中文标题/摘要改写 | 英文标题与摘要原文 + 规则生成中文阅读提示 + 摘要结论句摘录 | 不生成新的研究事实，不虚构缺失摘要 |
| 向量 + 模型判断事件与后续进展 | DOI/PMID/arXiv/规范化标题合并 + 跨源计数 | 不做跨标题语义聚类，不声称追踪同一事件后续 |
| 独立来源热度，24 小时半衰期 | 证据 + 相关性 + 跨源加成后按 24 小时半衰期衰减 | 不是社交媒体热度、引用数或影响因子 |
| 日报/周报/月报 | 每日简报 + 历史归档；同日多次刷新更新当日版本 | 暂不做周报/月报，不调用模型写总述 |
| React Router SSR + Fastify + PostgreSQL | 原生静态壳 + 客户端 hash 路由 + 构建期生成 JSON | 无可写后台、无 MCP 服务器、无用户账号 |
| 网页 / RSS / API / MCP / Agent Markdown | 网页 / RSS / 分方向 RSS / JSON / `llms.txt` | 静态 JSON 不是实时数据库查询；搜索在浏览器本地完成 |
| pg-boss 调度与 Docker Compose | GitHub Actions schedule + Pages artifact 部署 | 定时可能被 GitHub 延迟；无 SLA |
| 付费调用回执与预算熔断 | 无付费调用；每个信源异常隔离 | 从设计上消除模型与采集 API 费用 |

## 重组后的 12 个研究方向（4 个主题域 × 3）

| 主题域 | 方向 | 代码 ID | 调整说明 |
|---|---|---|---|
| I 发现与转化 | 01 分子设计、药物发现与转化 | `molecular-drug` | 合并原“蛋白质结构预测与分子设计”和“药物发现与临床转化”，贯通结构、生成、筛选、重定位与临床转化 |
| | 02 基因组与变异解读 | `genomic-variants` | 保留并扩展到非编码/剪接变异、变异分类与多基因风险 |
| | 03 细胞组学与虚拟细胞 | `single-cell` | 保留单细胞/空间组学、虚拟细胞与扰动预测 |
| II 诊断与监测 | 04 医学影像、内镜与筛查 | `medical-imaging` | 保留并强调临床效果、工作流与外部验证 |
| | 05 数字病理、液体活检与分子诊断 | `digital-pathology` | 合并原“液体活检与多癌种早筛”和“数字病理与分子标志物”，同为组织/血液分子诊断 |
| | 06 生理监测、可穿戴与器械预警 | `physiology-monitoring` | 由单纯心电/围术期扩展为心电、PPG/可穿戴、EEG、连续监测与 AI 器械 |
| III 精准医疗与临床研究 | 07 疾病建模、数字孪生与预后 | `digital-twin` | 纳入一般预后、进展与风险建模，避免与治疗获益混淆 |
| | 08 精准治疗与个体化获益预测 | `precision-treatment` | 更聚焦治疗反应、个体化获益、剂量与治疗选择 |
| | 09 临床试验、真实世界证据 | `clinical-trials` | 保留试验匹配/设计、RWE、目标试验模拟与外推性 |
| IV 临床智能与健康系统 | 10 临床决策支持与医学大模型 | `medical-llm` | 保留临床推理、诊断、分诊与决策支持；LLM/基础模型另作跨方向方法标签 |
| | 11 生物医学智能体与实验室自动化 | `biomedical-agents` | **新增**：AI 科学家/共科学家、多智能体、实验规划、闭环实验、机器人液体处理与自驱动实验室 |
| | 12 医疗 AI 治理、安全与公平 | `ai-governance` | **新增**：监管与问责、患者安全、上市后监测、算法偏见与公平、隐私、卫生经济学、可及性 |

分类由 [ai4s/taxonomy.py](ai4s/taxonomy.py) 中每个方向的关键词权重和 PubMed 检索式驱动；新的治理与智能体方向设置了更高的最低命中门槛，避免普通临床研究中偶然出现的 “bias / cost-effectiveness / automated” 被误分。新方向同时有定向 PubMed 与 arXiv 检索保障覆盖。LLM、基础模型、图神经网络等仍通过 `ai_methods` 作为**跨方向的方法标签**保留，不再让单一技术吞掉所有临床专科主题。

## 架构

```text
公开信源（独立失败、超时重试）
  ├─ PubMed：宽检索 + 核心期刊 + 12 个方向定向检索（近 21–45 天）
  ├─ ClinicalTrials.gov v2：招募中/活跃/尚未招募的 AI 相关研究
  ├─ medRxiv / bioRxiv / arXiv：近几日相关预印本
  ├─ arXiv：通用医学 AI + 生物医学智能体/自驱实验室定向查询
  └─ Nature Medicine / Nature Biotechnology / npj Digital Medicine RSS
             │
             ▼
scripts/refresh.py（GitHub Actions ubuntu-latest，Python 3.12）
  merge_items()     DOI/PMID/arXiv/规范化标题合并，优先级高来源保留为主记录
  classify()        竞争式方向命中，弱命中回退；保留置信度
  enrich_item()     研究设计线索、证据/相关/新鲜度/热度、规则阅读提示、摘要结论句
  build_digest()    当日新增 + 跨方向领读 + 72h 回看兜底 + 规则总述
  publish()         写 dist/ 静态壳 + data/*.json + feed.xml + feeds/*.xml + llms.txt
             │
             ├─► state/heartbeat.json, seen.json, source_health.json（小状态，CI 提交）
             ├─► archive/digests/YYYY-MM-DD.json（日报快照，CI 提交）
             └─► dist/（上传 Pages artifact）
                       │
                       ▼
               GitHub Pages（HTTPS 静态站点）
                       │
       ┌───────────────┼───────────────┐
    原生 Web App     RSS / JSON      Agent / llms.txt
```

更详细的模块说明见 [docs/architecture.md](docs/architecture.md)。

## 目录

| 路径 | 内容 |
|---|---|
| [ai4s/taxonomy.py](ai4s/taxonomy.py) | 4 个主题域、12 个方向、关键词权重、PubMed 检索式、方向门槛 |
| [ai4s/scoring.py](ai4s/scoring.py) | AI 相关性门槛、方法抽取、研究设计识别、证据/相关/编辑/热度评分、结论句抽取、中文阅读提示 |
| [ai4s/sources/](ai4s/sources/) | PubMed、medRxiv/bioRxiv、ClinicalTrials.gov、arXiv、Nature RSS 采集器 |
| [ai4s/pipeline.py](ai4s/pipeline.py) | 并发采集、跨源合并、快照构建、状态与源健康 |
| [ai4s/digest.py](ai4s/digest.py) | 每日简报与 72 小时回看兜底 |
| [ai4s/publish.py](ai4s/publish.py) | JSON、RSS、`llms.txt`、sitemap 与静态资源发布 |
| [scripts/refresh.py](scripts/refresh.py) | 刷新入口（`--offline-fixture` 可做离线演示） |
| [web/](web/) | iOS 风格静态前端（HTML/CSS/原生 JS/PWA/Service Worker） |
| [tests/test_core.py](tests/test_core.py) | 相关性、分类、合并、日报兜底、RSS 发布等单元测试 |
| [.github/workflows/refresh.yml](.github/workflows/refresh.yml) | 每 3 小时刷新、测试、提交小状态、部署 Pages |
| [docs/aihot-analysis.md](docs/aihot-analysis.md) | AIHOT 深入分析、对本站的映射、借鉴与差异 |
| [docs/taxonomy-rationale.md](docs/taxonomy-rationale.md) | 为什么重排 12 个方向、合并/新增逻辑与边界规则 |
| [state/](state/)、[archive/](archive/) | CI 维护的小状态与日报归档 |

## 本地开发与测试

需要 Python 3.12 与 Node.js（仅用于 `node --check` 语法检查；运行站点无需 Node）。

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -p "test_*.py" -v
python scripts/refresh.py --dist dist --state state --archive archive
python -m http.server 8765 --bind 127.0.0.1 --directory dist
# 打开 http://127.0.0.1:8765/
```

离线快速预览不访问任何外网：

```bash
python scripts/refresh.py --dist dist-smoke --state state-smoke --archive archive-smoke --offline-fixture
python -m http.server 8765 --bind 127.0.0.1 --directory dist-smoke
```

> 本地网络环境可能对 PubMed/arXiv/部分期刊的 TLS 连接有限制；GitHub Actions 运行器可正常访问全部 8 个信源。若某次本地刷新只有部分源成功，站点仍能用已有记录生成降级预览。不要提交 `dist*/`、`state/`、`archive/` 的本地实验数据；CI 会自行维护。

## 更新、运维与自定义

- **自动更新**：`.github/workflows/refresh.yml` 的 cron 为 `23 */3 * * *`（UTC），对应北京时间每天 00:23、03:23、06:23、09:23、12:23、15:23、18:23、21:23。GitHub 在高峰时段可能延迟/跳过；实际更新时间以页面底部与 `state/heartbeat.json` 为准。
- **手动刷新**：
  ```bash
  gh workflow run refresh.yml -R ForrestGump618/ai4s-medicine-hot
  gh run list -R ForrestGump618/ai4s-medicine-hot --limit 3
  ```
  也可在仓库 Actions 页面点击 `Refresh radar and deploy Pages` → `Run workflow`。
- **查看状态**：`state/heartbeat.json` 记录最近运行、状态、条数、错误；`state/source_health.json` 记录每个来源；页面 `/about` 也展示来源状态。
- **调整来源频率/条数**：在对应 `ai4s/sources/*.py` 中修改 `retmax`、日期窗口、`pageSize` 等。遵守 NCBI 请求频率（已内置 0.46s 间隔与 429 重试）。
- **新增来源**：实现 `BaseAdapter.collect()`，返回统一记录字段并在 `ai4s/sources/__init__.py` 注册；确保只采集公开摘要元数据并指向原文。
- **调整方向或评分**：修改 [ai4s/taxonomy.py](ai4s/taxonomy.py) 的权重/检索式或 [ai4s/scoring.py](ai4s/scoring.py) 的权重；运行单元测试并用 `--offline-fixture` 检查。评分阈值目前是手设初值，**没有经过标注集校准**；若用于正式编辑运营，应先按方向抽样标注再调参。
- **修改界面**：样式集中在 [web/assets/app.css](web/assets/app.css)，逻辑在 [web/assets/app.js](web/assets/app.js)。修改后运行 `node --check web/assets/app.js`，推送到 `main` 会自动重新部署。
- **GitHub Pages 配置**：仓库 Settings → Pages 使用 `GitHub Actions` 构建源；不需要 `gh-pages` 分支。首次启用可用 API 或界面完成。
- **长期活跃**：CI 每次运行都写 `state/heartbeat.json` 并提交，若在公共仓库中仓库 60 天没有活动，GitHub 可能暂停定时工作流；心跳提交可保持活跃。若仍遇暂停，在 Actions 页面重新 Enable workflow 或手动运行一次即可。
- **回滚**：页面是 Git 管理的静态产物，回滚代码提交并重跑 workflow 即可；日报历史保留在 `archive/digests/`。不要删除已跟踪的日报归档，否则历史期数会丢失。
- **运行成本**：只使用公开免费 API、GitHub Actions 免费额度和 Pages。GitHub 对公共仓库 Actions 有合理使用政策；本工作流单次约 20–40 秒、每日 8 次。

## 数据与内容声明

- 本站是个人科研资讯工具，**不构成医疗建议**，不替代系统综述、指南或医生判断。
- 预印本未经同行评议；ClinicalTrials.gov 在研登记没有疗效结论；期刊新闻/观点不等同于原始研究。
- 自动阅读提示、标签与摘要结论句由规则生成或从摘要摘录，可能有误；所有条目均链接原始来源，**请以原文为准**。
- 标题、摘要、作者与期刊元数据的版权属于原作者及出版方；本仓库不转载受版权保护的全文，不提供付费内容。
- 本项目是独立实现，不是 AIHOT 官方部署，与 AIHOT 作者或原始 AI4S 导读作者无隶属关系；不使用 AIHOT 名称和 Logo，不包含其私有信源、提示词或运营数据。

## 致谢与参考

- [KKKKhazix/AIHOT](https://github.com/KKKKhazix/AIHOT)（MIT）：开源引擎与公开设计文档，启发了多源聚合、证据化热度、日报、Agent 读本等产品结构。
- [AIHOT 线上站](https://aihot.news)：用于对照分析公开页面与 API 行为。
- 用户提供的 `AI4S-Medicine.html`：原始三层 12 方向导读，作为重组的素材与参照，而不是最终目录。
- 各公开信源：NCBI PubMed / E-utilities、ClinicalTrials.gov、medRxiv、bioRxiv、arXiv、Nature Portfolio 官方 RSS。
