# AI4S Medicine · 医学 AI 研究索引

**在线地址**：https://forrestgump618.github.io/ai4s-medicine-hot/  
**代码仓库**：https://github.com/ForrestGump618/ai4s-medicine-hot

一个面向医学与临床研究的 AI 进展索引。聚合期刊论文、预印本、临床试验注册、学术索引与机构动态，按研究方向整理可追溯的记录，并以静态站点发布在 GitHub Pages。不需要常驻服务器、数据库或大模型 API Key。

**科研站点网络**：与 Echo 博客、临床证据雷达互通；同网络的 [BioLib](https://forrestgump618.github.io/BioLib/) 聚焦形式化生物学与自动发现。

![界面预览](docs/assets/home-desktop.png)

## 功能概览

- **198 个采集入口**。使用 PubMed、Europe PMC、OpenAlex、Crossref 等索引，期刊订阅、预印本、试验注册和机构动态。Crossref 按 12 本期刊的 ISSN 分组补充在线发表记录，另有 8 个 JMIR 直接订阅。入口数不等于当次在线数或独立研究数，实时状态见“方法与信源”。检索窗口与翻页次数有界。
- **期刊后备检索**。45 本期刊使用公开 ISSN 对照表，直接订阅异常时按 [Europe PMC](https://europepmc.org/RestfulWebService) 索引分批检索近 21 天的题名与摘要。每批最多 9 本、200 条，最多 2 批并发，主源独立重试。明确标出后备有效零命中、窗口截断和失败，索引记录与直接订阅不会重复计作研究。
- **研究追踪**。在“研究追踪”页或方向详情选择方向，本机记录起始快照与已读时间。可筛选新增论文、预印本和试验登记，点击“全部标为已读”更新阅读进度。
- **版本溯源**。详情页按 [Crossref 登记关系](https://www.crossref.org/documentation/schema-library/markup-guide-metadata-segments/relationships/) 和 [bioRxiv / medRxiv](https://api.biorxiv.org/) 元数据提供版本链接。未登记的关系可能遗漏，不以同名猜测正式发表。
- **3 个板块、12 个研究方向**：发现与实验、临床诊疗与监测、证据与健康系统；每个板块 4 个方向。
- **内容分层**：研究层只保留有原始方法/结果的同行评议论文、达到门槛的预印本与干预性在研试验；新闻观点、教育/护理调查、小规模 pilot、低价值综述、更正/撤稿声明与数据存储平台记录不进入发布快照。普通期刊中的常规回顾性 ML 应用需具备前沿 AI 方法或更强研究设计，系统综述仅在顶级/高影响力专科期刊保留。资讯层、开源项目与中水平来源按较宽的相关性门槛独立展示，并继续排除融资/订阅等商业噪声；它们不会进入研究精选、每日简报或热度榜。
- **规则精选与证据合并**：主题相关性、证据线索与时效性；DOI、PMID、arXiv、NCT 与规范化标题合并同一记录；数据库/索引重复只保留来源，不计为独立证据或热度。
- **可追溯阅读**：每条记录保留原始链接、DOI/PMID/NCT/arXiv 标识；详情页提供结论摘录、摘要原文、研究设计、数据规模、开放资源与指标解释，不生成泛化的阅读提示。
- **每日简报**：只从通过严格精选门槛的记录中选稿，不强制凑数；无新入选时回看近 72 小时并明确不计入当日新增；历史简报按期归档。
- **长期研究目录**：`data/research-history.json` 保留曾收录研究的紧凑元数据，不随滚动新闻窗口或快照容量被清除。
- **研究级去重**：DOI、PMID、arXiv、NCT 与作者/年份标题相似度联合去重；数据存储平台记录不会被标为同行评议论文。
- **搜索与收藏**：`⌘/Ctrl + K` 或 `/` 打开搜索面板，可按题名、摘要、方向、期刊、方法检索；收藏仅保存在当前浏览器。
- **Echo 站点网络**。共用主站配色、日夜偏好与交互动效。首页只读取 data/home.json。浏览器每分钟检查 data/version.json，切换到完整目录后再读取列表，全文搜索与摘要按需加载。
- **无干扰刷新**：后台约每 5 分钟拉取公开来源；浏览器每分钟检查一次数据版本，仅内容变化时才静默替换，不重载页面、不出现白屏/消失动画；阅读详情、滚动超过 160px 或正在输入时只更新内存快照，下一次导航生效。

## 研究方向（3 × 4）

### I 发现与实验

1. **分子结构与生成设计** `molecular-design`：蛋白质、RNA、抗体等结构预测与生成式分子设计、相互作用。
2. **基因组与多组学建模** `multiomics-modeling`：变异效应与遗传病、非编码调控、单细胞/空间组学与扰动响应。
3. **药物发现与药理建模** `drug-pharmacology`：靶点、虚拟筛选、先导物、重定位、ADMET/PK/PD、药物毒性。
4. **自主实验与科研智能体** `autonomous-lab`：AI 科学家/共科学家、多智能体、实验规划、自驱动实验室与机器人实验。

### II 临床诊疗与监测

5. **医学视觉与计算病理** `visual-diagnosis`：放射影像、内镜、超声与全切片图像、计算病理基础模型。
6. **分子诊断与早期发现** `molecular-diagnostics`：液体活检、ctDNA/cfDNA、甲基化/片段组学、多癌种早筛。
7. **生理感知与医疗设备** `physiological-devices`：心电/脑电/PPG、可穿戴、围术期与重症预警、AI 医疗器械。
8. **疾病轨迹与个体化治疗** `disease-therapeutics`：数字孪生、疾病进展与预后、治疗响应、个体化获益与剂量决策。

### III 证据与健康系统

9. **临床推理与决策支持** `clinical-reasoning`：大模型/基础模型/多模态模型、临床推理、鉴别诊断、分诊、病历与决策支持。
10. **临床研究与真实世界证据** `trials-realworld`：入组匹配、试验设计、EHR/RWE、目标试验模拟与外推性。
11. **医疗 AI 安全与治理** `safety-governance`：监管、患者安全、上市后监测、偏见与公平、隐私、可解释性与报告规范。
12. **卫生系统实施与公众健康** `health-systems`：实施科学、临床工作流与医护负担、卫生经济学、基层/远程医疗、资源有限地区与公众健康。

设计说明见 [docs/taxonomy.md](docs/taxonomy.md)，信源与会议/期刊清单见 [docs/high-level-sources.md](docs/high-level-sources.md)，AIHOT 信源对照与采集方式见 [docs/aihot-adoption.md](docs/aihot-adoption.md)，aiphas.ai 信源/设计研究与公众号、翻译、周报可行性见 [docs/aiphas-study.md](docs/aiphas-study.md)，公众号接入清单见 [docs/wechat-sources.md](docs/wechat-sources.md)。每条记录只有一个主方向；LLM、图神经网络、多模态模型等另存为跨方向的方法标签。

## 架构

```text
198 个采集入口（并行、各自重试与失败隔离；覆盖顶刊/专科期刊、高水平会议、预印本、试验、精选 GitHub、研究博客、国内外 AI/医疗/科技资讯）
        │
        ▼
scripts/refresh.py（Python 3.12 + requests）
  merge_items → classify → enrich_item → build_digest → publish
        │
        ├─ state/seen.json            首次发现、去重与趋势记忆（仅新材料变化时更新）
        ├─ archive/digests/*.json     每日简报归档（内容不变时复用原文件）
        └─ dist/                      Pages 静态产物
              │
              ▼
GitHub Actions（约每 5 分钟）→ 有新材料变化才部署 GitHub Pages
              │
              ▼
    浏览器：首页 / 全部 / 方向 / 热度 / 简报 / 收藏 / 说明
    每分钟静默比较版本；内容变化时无闪烁替换数据
```

详细字段、算法与部署见 [docs/architecture.md](docs/architecture.md)。

## 目录

| 路径 | 说明 |
|---|---|
| [ai4s/taxonomy.py](ai4s/taxonomy.py) | 3 个板块、12 个方向、关键词权重、检索式与方向门槛 |
| [ai4s/scoring.py](ai4s/scoring.py) | 相关性、证据、评分、研究设计、结论句抽取、阅读提示 |
| [ai4s/sources/](ai4s/sources/) | 各公开来源适配器 |
| [ai4s/pipeline.py](ai4s/pipeline.py) | 采集编排、研究级去重、准入过滤、版本稳定性、状态与长期历史 |
| [ai4s/digest.py](ai4s/digest.py) | 每日简报生成 |
| [ai4s/publish.py](ai4s/publish.py) | JSON、RSS、`llms.txt`、sitemap 与静态发布 |
| [scripts/refresh.py](scripts/refresh.py) | 刷新入口（`--offline-fixture` 可离线演示） |
| [web/](web/) | 原生 HTML/CSS/JS 前端（Echo 黑白与珊瑚红）与 PWA 资源 |
| [tests/test_core.py](tests/test_core.py) | 核心单元测试 |
| [.github/workflows/refresh.yml](.github/workflows/refresh.yml) | 定时采集、条件提交与条件部署 |
| [docs/taxonomy.md](docs/taxonomy.md) | 方向体系设计原则与边界 |
| [docs/architecture.md](docs/architecture.md) | 数据流、评分、刷新、部署与 QA |
| [docs/aihot-analysis.md](docs/aihot-analysis.md) | 对 AIHOT 线上站与开源实现的独立分析 |

## 本地运行

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -p "test_*.py" -v
python scripts/refresh.py --dist dist --state state --archive archive
python -m http.server 8765 --bind 127.0.0.1 --directory dist
```

离线快速预览（不访问外网）：

```bash
python scripts/refresh.py --dist dist-smoke --state state-smoke --archive archive-smoke --offline-fixture
python -m http.server 8765 --bind 127.0.0.1 --directory dist-smoke
```

## 更新与部署

- **刷新频率**：GitHub Actions cron 为 `*/5 * * * *`（平台最短调度间隔约 5 分钟，峰值时可能延迟）。每次运行都采集；只有新记录/简报材料变化时才提交状态并重新部署 Pages，因此不会每次运行都刷部署。
- **浏览器端**：每 60 秒请求一次元数据版本。版本不变不做任何事；版本变化才在后台预取新快照并静默替换数据。不会出现整页刷新、白屏、淡出消失或提示框打断。
- **阅读保护**：在详情页、搜索面板打开、正在输入或页面已滚动超过 160px 时，新快照只更新内存，不重绘当前页面；下一次导航或回到列表时使用最新数据。
- **手动刷新**：点击右上角刷新按钮可立即检查一次，保持当前页面和滚动位置。
- **失败隔离与内容保留**：每个来源独立重试；部分来源失败时，刷新脚本会从当前线上快照回填已有记录并与新抓取合并，继续发布完整内容并在说明页标记异常来源，不让已有记录因上游短暂故障而消失。
- **GitHub Actions 部署**：push 和手动触发总会重新构建并部署；定时触发仅在有新材料变化时部署 Pages。Pages 构建源为 GitHub Actions。

## 验证

- 单元测试：22 项通过，覆盖 3×4 方向结构、分类、跨源合并、去重与热度独立性、数据仓库误判防护、期刊层级防误判、原始研究/低价值内容筛选、结论句抽取、评论过滤、日报不凑数、RSS、`seen`/版本稳定性与研究属性提取。
- 浏览器 QA：桌面与手机视口验证首页、全部筛选/排序、方向地图、方向详情、热度、简报、说明、搜索、收藏、深色模式。
- 无障碍：axe-core 4.10.3 扫描 16 个桌面/移动视图全部通过（含对比度、ARIA、标题层级、焦点和控件名称）。
- 功能与布局：11 个视口/缩放等效宽度（960–2400px） × 9 个路由的文本碰撞、横向溢出与控件遮挡扫描结果为 0；搜索、筛选组合、分页、收藏持久化、深链接、前进/后退与深色主题通过。
- 线上 HTTP：首页、CSS、JS、图标、数据 JSON、RSS 与 `llms.txt` 均通过 GitHub Pages HTTPS 返回 200。

## 使用边界

- 本站是科研信息工具，不构成医疗建议，不替代系统综述、临床指南或医生判断。
- 预印本未经同行评议；在研临床试验登记不代表疗效；新闻动态需回到原始发布核对。
- 自动阅读提示、方向标签与摘要结论句来自规则或原文摘录，可能有误差；请以原始来源为准。
- 标题、摘要、作者与期刊元数据的版权属于原作者与出版方；本站不转载全文。
- 本项目为独立实现，不代表任何其他站点或机构。

## 读者评论

详情页评论通过 Utterances 托管在 GitHub Issues，配置与一次性安装说明见 [docs/comments.md](docs/comments.md)。

## 高质量来源与跨渠道热点聚合（2026-12-17 修订）

- 来源注册表收敛为 **190 个独立高质量来源**：保留 PubMed、ClinicalTrials.gov、OpenAlex、Europe PMC、medRxiv/bioRxiv、精选 arXiv 分类、PubMed 索引、Nature Portfolio、The Lancet、NEJM、Cell Press、Science/AAAS、BMJ 系列专刊、PLOS 高选择性专刊（不含 PLOS ONE）、eLife、AHA/ASCO 顶刊、官方卫生机构与哈佛/MIT 等机构博客，以及原有 AI 实验室官方博客、技术媒体和精选公众号。
- **MDPI 与 Frontiers 被明确禁止**：来源目录、采集器、RSS 抓取、旧快照 carry-forward、digest、翻译缓存与研究历史归档都要过滤并清除这两个出版商；旧记录不会因缓存或历史归档重新出现。
- 其余高质量 RSS/Atom 来源按 `interval_minutes=120` 交错轮询，失败源沿用降级冷却机制。
- 新增 `data/hot.json` 与新版「热点聚合」页：借鉴 AIHOT 开源热度算法（MIT）——48 小时证据窗口、24 小时半衰期、独立来源每人只计一次、`heat = Σ 0.5^(age_hours/24)`、至少两个独立来源参与；提供新事件/快速升温/升温中徽章、6 小时趋势、渠道构成与单条热度速递。
- 原有单条证据/相关性/时效排序保留在精选与全部动态；热点聚合专用于同一事件的多渠道报道。


## V2 audit branch (`v2-audit-upgrade`)

- Add-only protocol v2 (`ai4s/protocol_v2.py`): `schema_version=2`, `content_id/canonical_id/event_id`, topics/entities, optional `quality_dimensions`, `source_urls`; existing JSON keys kept.
- Explainable `quality_dimensions` in `scoring.py`: topic relevance, evidence signal, novelty-recency signal, reproducibility signal (with basis); `technical_innovation/performance_gain/deployment_cost` explicitly null (not evaluated), plus `score_components`; existing `editorial_score` unchanged.
- Identity-first event/hot v2 (`ai4s/hotscore.py`): identifier priority, exact-title/high-precision title grouping, independent source dedupe, separate importance vs propagation heat, version history/update count; RSS journal parser records feed-declared images only.
- Tests: `python -m unittest discover -s tests -p "test_*.py"` → 31 passing locally (22 original + 7 hotscore v2 + 2 protocol v2).
- Local refresh validated into `qa/v2branch-dist` (769 items, 4 V2 hot events after final threshold recompute); not merged/pushed/deployed. Details in workspace `deliverables/v2/`.

- Targeted upstream web V2 UI: `quality_dimensions` bars (rule scores vs 未评估), event scientific importance, update count/version labels and `topics` tags in detail; tests `tests/test_web_v2.py`.

- Archive/site polish: daily archive is one left-aligned row: up to 5 recent day chips on the left, right-aligned 往日 button opens the compact native popover calendar (356×251, 32px day cells) below the trigger aligned to its right edge; no layout shift, month switch in place, Esc/outside click close. Topics cards are 4-up on wide desktop, 2-up ≤1180px, 1-up on phones. Verified locally in headless Chromium (row height 34, left/right deltas 0, popover right delta 0, digest top unchanged 280px, 0 JS errors).

## SEO、访问统计与独立周报

- `ai4s/publisher_extras.py` 在 `publish()` 内生成可抓取静态文章页（`items/<id>.html`，canonical/OG/JSON-LD）、`weekly/` 独立周报（最新与历史归档）、完整 `sitemap.xml`、`robots.txt`、`feed.xml`（保留原有全局/分方向 RSS）。
- 首页与静态页接入 Busuanzi（总访问/访客），主页脚展示计数；顶栏/侧栏有“周报”入口与 RSS。
- 周报参数独立保存在根目录 `weekly_config.json`；每期快照存 `archive/weeklies.json`（保留 26 期）。数据入口 `data/weekly.json`、`data/weekly/index.json`、`data/weekly/<week_id>.json`。
- 测试：`tests/test_publisher_extras.py`；当前套件 35 项。

### 周报与访问统计最终布局（2026-12-18 更新，优先于上文旧描述）

- 周报不再作为独立页面：现在内嵌在原站点 SPA 的 `#/weekly` 路由（可在 `#/weekly/<week_id>` 直达某一期）；`weekly/index.html` 仅保留一个跳转到 `#/weekly` 的兼容重定向；sitemap 不再包含旧周报静态页。
- 导航位置：AI4S 的“每周周报”位于“我的”分组之外、紧接“每日简报”下方；临床没有每日简报，放在“热点聚合”下方。首页顶栏“周报”快捷入口指向 `#/weekly`。
- 周报页含历史查询下拉框（读取 `data/weekly/index.json` 与 `data/weekly/<week_id>.json`），可切换往期；保留统计、分组精选卡片、多来源事件与归档数据（`archive/weeklies.json`）。
- 访问统计移到侧栏“自动更新中/持续追踪”卡片正上方（原页脚计数已移除）：全站访客（Busuanzi `site_uv`）、今日访客（Abacus 公共计数 API，按北京时间日期，以浏览器本地日标记每日计一次，属于每日独立浏览器近似）、总访问（Busuanzi `site_pv`）；数字自动千分位格式化并隐藏占位符。
- 本地 Chromium 验证：两站 `#/weekly` 渲染精选卡片，历史下拉切换到 `2026-W50` 后 URL 变为 `#/weekly/2026-W50` 且内容更新；访问统计面板位于自动更新卡片上方（临床 panelBottom=868 < autoTop=878；AI4S 833 < 843）；临床实测三项数值 8,449,625 / 3 / 11,329,731（随访问实时变化），AI4S 今日访客与全站/总访问脚本均正常加载；无 JS 错误。

### 跨周收录与归档修正（v2 归档状态）

- **收录周归属唯一**：每个条目只按首次采集时间 `first_seen_at` 归周；只有缺少 `first_seen_at` 的历史记录才退回 `published_at`。有效 `first_seen_at` 在另一周时不会再用 `published_at` 重复归入本周，解决“上周收录、本周发表/更新”在两周重复计数或跨周漂移。
- **周内累计池**：`archive/weeklies.json` 升级为 `weekly-archive-v2`，保存当前周的 `seen_ids` 与累计候选池 `pool`。同一周后续刷新会把新收录条目并入池中；即使某条记录从当前抓取窗口消失，周报仍保留它；`new_items` 使用本周累计去重收录数，不再因快照轮换缩小。
- **周界冻结与重置**：进入新一周后，上一周报告保持不变；累计池与 `seen_ids` 重置，只接收新一周首次收录的条目；没有任何新收录时周报为空，不再把上周记录借来充当本周候选。
- **事件周界过滤**：本周多来源事件只收录 `first_at/latest_at` 落在本北京时间周窗口内的事件，周一预热时不会把上周热点事件带入新周周报。
- **旧归档迁移**：现有 v1 归档（只有 reports）会以当周已精选条目和原 `new_items` 基线初始化，再并入当前条目，不丢失历史快照；后续保存为 v2。
- 测试：`tests/test_publisher_extras.py` 新增跨周用例（W51/W52、首次采集与发表日期跨周、同周条目消失后再收录、周切换归档冻结、事件周界、旧归档迁移）。当前套件 clinical 20 项 / AI4S 38 项全部通过。

### 采集稳定性与库存连续性（2026-12-20 事故修复）

- **根因**：2026-12-19T20:40–20:51Z，GitHub Actions 访问本站已发布 `data/items.json` 时返回非 200/非列表；旧代码只把线上快照作为 carry-forward，且对非 OK 响应没有告警，导致一次刷新只带上当次部分源记录（临床 717→161、AI4S 814→377）并覆盖了线上快照；后续只能从较小快照慢慢恢复。
- **持久库存快照**：新增 `state/inventory-snapshot.json.gz`（确定性 gzip，CI 随 state 提交，已强制 `git add -f`）。每次刷新优先从该本地仓库快照 carry-forward，线上快照仅作为增量；刷新成功发布后原子更新该文件。不再依赖 Pages 在线可用性。
- **收缩护栏**：若新快照相对持久快照少于 85%（且旧库存≥20 条），刷新在发布前直接失败退出，不覆盖线上页面/状态，等待人工或下次重试；线上快照响应非 200/非 list 时会打印明确告警。
- **恢复**：临床从事故前 Pages artifact（717 条全量）合并当前线上/历史 QA 恢复至 723 条；AI4S 从历史 QA 全量记录、当前线上记录、`research_history`/`seen` 的 first_seen 元数据恢复并重建至 809 条（原 412 条）。恢复快照已写入两仓库 `state/inventory-snapshot.json.gz`。
- **采集源修复**：AI4S RSS 适配器改为浏览器 UA + 显式 RSS/Atom `Accept`，已恢复 Ars Technica、NVIDIA Blog、The Scientist（线上均 status=ok）；Harvard HMS 本地直连可解析，但 GitHub runner 仍收到反爬/挑战内容报 ParseError，已从两站 catalog 移除；同时移除无效的 arXiv `q-bio.BR` 分类源与返回 406 的 eLife RSS 源（论文仍由 PubMed/Europe PMC/OpenAlex 覆盖）。旧 quarantine 已清理，修复源已重新探测。
- **测试**：新增 `tests/test_inventory_snapshot.py`（压缩快照确定性读写、损坏回退、收缩护栏阈值）；两站全量单测通过（clinical 22 项 / AI4S 40 项）。
- **保留策略说明**：AI4S 页面的“在库记录”是滚动活跃窗口（快照上限 900，论文/预印本 75 天、试验 180 天、仓库 3650 天，经过准入过滤），`archive/research_history.json` 是更长期的全量目录；临床窗口为 240 天。此次修复后正常滚动淘汰仍会缓慢发生，但不会因抓取/carry 失败再次断崖式掉库。
