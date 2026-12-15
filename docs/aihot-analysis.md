# AIHOT 实现分析（截至 2026-12-15）

## 1. 分析对象与方法

本次分析覆盖两个层面：

1. **线上行为**：[aihot.news](https://aihot.news/) 首页、`robots.txt`、`/api/health`、`/api/v1/agent` 的 Agent 使用说明、站点结构与压缩响应行为。分析时首页主视觉为 AIHOT 精选与实时热点，含 `精选 / 全部 / 热点 / 日报 / 模型榜 / 更多` 导航，以及 `内容 / 模型 / Agent` 分组；首页条目带来源、时间、AI 评分、热度与分类。线上返回了 `server: nginx`、`x-aihot-policy-version: 1.1` 等响应头。
2. **开源实现**：`https://github.com/KKKKhazix/AIHOT` 的 `main` 分支，浅克隆快照提交 `34f6e90`（2026-12-15）。这是作者公开的引擎与框架，README 明确说明线上与开源共用引擎，但线上私有信源、运营数据与部分 AI 行业专属模块不在开源仓库内。

以下内容是对公开信息的分析，未使用任何未公开访问、未绕过登录或付费墙。

## 2. 线上产品与接口

### 2.1 内容入口

AIHOT 的 Agent 使用说明列出：

- `/api/v1/agent/latest`：最新精选；可用 `window=24h/7d`、`category=`、`mode=all`、`limit=`。
- `/api/v1/agent/search?q=`：最近 7 天搜索，可限 `window=24h`。
- `/api/v1/agent/hot`：热点/事件与来龙去脉。
- `/api/v1/agent/daily`、`/weekly`、`/monthly`：最新或指定周期（如 `2026-W39`、`2026-09`）日报、周报、月报。
- `/api/v1/agent`：按用户问题选择地址的 Agent 读本，返回整理好的中文 Markdown。
- `/openapi-v1.json`、`/agent`、`/llms.txt`、RSS、MCP、sitemap 等公开出口。

说明中标注接口版本统一为 `2.0.0`、匿名只读无需 API Key；接口/RSS **必须带 `Accept-Encoding: gzip` 或 `br`**，否则返回 `406 compression_required`。实测 `/api/v1/items` 与 `/api/v1/feed?limit=2` 在普通 curl 下为 `406`；`/api/v1/agent` 压缩后返回 Markdown；`/api/health` 返回 `{"ok":true,"db":"ok","ms":0,"release":"20261215002412-f9c31c5a2f"}`。这说明健康检查会直接探数据库并返回发布版本号。

### 2.2 分发、缓存与限制

- 机器人规则允许 AI 检索爬虫访问 `/api/v1/`、`/api/mcp`、`/api/img-proxy`，但禁止 `/admin/` 等。
- Agent 文档写明：同一 IP 每小时接口、RSS、文章文本版合计 150 次；分钟级超过约 60 次会收到 `429` 与 `Retry-After`；不建议程序化同步使用 Agent 入口，应使用 JSON 接口与 `aihot-api/2.0.0` UA。
- 首页实测经代理返回 `EO-Cache-Status: RefreshHit`；静态化内容与缓存层配合降低源站压力。
- `/api/health` 可用于观测应用与数据库；Agent 文档还说明必须使用压缩，减少传输体积。

## 3. 开源引擎结构

### 3.1 技术栈与进程

根据 `README.md`、`docs/architecture.md`、`package.json`、`docker-compose.yml`：

| 部分 | 技术 |
|---|---|
| 运行时 | Node.js ≥ 24.22.1，直接运行 TypeScript |
| Web | React Router 8.5.3 SSR、React 19.3、Tailwind CSS |
| API | Fastify |
| 数据与队列 | PostgreSQL 17、pg-boss |
| 运行 | Docker Compose：`db`、`setup`、`api`、`worker`、可选 `caddy` HTTPS profile |
| 包组织 | npm workspaces：`apps/*`、`packages/*`、`site`、`industry`、`modules/*` |

三个主进程：

- **api**（`apps/api/`）：Fastify，负责站点私有接口 `/api/site/`、公开 API `/api/v1/`、RSS、MCP、后台、图片代理、分享图、静态资源。
- **worker**（`apps/worker/`）：pg-boss 队列与定时任务；注册内容、信源、事件、通知、发布等任务，负责采集、模型调用、归组、热度、日报与清理。
- **web**（`apps/web/`）：SSR 网页，**只通过 HTTP 读 api**，不碰数据库、密钥或模型。

业务代码集中在 `packages/backend/src/`；站点身份、文案与模型选择在 `site/`；行业 KnowHow 在 `industry/`。模块机制允许把只属于某站的功能放进 `modules/`，通过 server/web 清单接入，避免污染共享框架。

### 3.2 采集层

信源分为六类（`packages/backend/src/sources/`）：

1. RSS（`rss.ts`）
2. 网页列表（`web-list.ts`，配选择器）
3. JSON 接口（`json-list.ts`）
4. X 账号搜索（`x.ts`，需 SocialData 等付费采集）
5. 公众号（`mp_account`，外部采集工具推送）
6. 其他外部推送（`external`，经 `/api/ingest/items`，token 与速率限制）

信源分级 `T1`（官方一手）、`T1_5`（官方账号/准官方）、`T2`（媒体与个人）；`participation_mode` 可把信源限定为 `editorial`、`hot_signal`（只作热度证据）或 `isolated`。采集器还处理抓取频率调优、失败原因、首次导入存量归档、超过 48 小时旧文不刷屏等。

导航文档显示示例 `industry/sources.json` 有 18 个公开 RSS 示例源，主要是海外 AI 公司/研究机构/媒体；线上生产名单不是开源内容。

### 3.3 内容与编辑管线

六步主流程（README 图示）：

1. **采集**：多源抓取 → 判重、抓原文。
2. **判断与写作**：预筛 → 两次独立评分 → 中文标题、摘要、推荐理由、结构化抽取（人/机构/事件/事实/分类/标签）→ 防模型臆造主体公司等检查。
3. **事件归组**：以标题摘要向量（未配向量服务时用文字重合）在近两周内召回候选，再由模型判断同一事件、后续进展或无关；写入前复核；人工归属不被覆盖。
4. **热度与事件页**：按事件算热度，48 小时内每个独立来源只计一次，24 小时减半；来源越多越靠前，并计算相对 6 小时前的上升/新出现。事件页有综述、进展和报道时间线。
5. **日报/周报/月报**：默认北京时间 08:00 日报（按规则编排，不调模型）；周一 10:00 周报、每月 1 日 10:30 月报从日报汇编，模型只写总述与栏目导读。
6. **发布**：统一公开读取层 `publication/` → 网页、RSS（精选/全部/全文/日报等）、API、MCP、Agent Markdown、`llms.txt`、sitemap、分享图。

### 3.4 工程治理

- **单一公开读取层**：所有出口走 `packages/backend/src/publication/` 的同一范围与证据规则，撤回、引用有效性与全文许可在各出口一致。
- **页面不调模型**：读者打开页面只读数据库已有结果；模型只在 worker 任务中运行。
- **回执与预算熔断**：模型、X、Jina 等付费调用先记回执，结果先存后用，重试/重启复用；按每分/小时/天限额暂停，控制成本。
- **安全阀**：`COLLECT_ENABLED`、`MODEL_CALLS_ENABLED` 与各推送/索引开关只有显式为 `true` 才开启；生产默认关闭。
- **后台与校准**：信源管理试抓、内容诊断、SelectBench 标注校准、逐步模型替换、预算、运行记录、告警；阈值 T1 60 / T1_5 65 / T2 76 是在 AI 行业样本上校准的。
- **部署要求**：Docker + Compose，Node.js 24 用于 `init-env`，OpenAI 兼容 LLM API Key；可选向量、SocialData、Jina、飞书等。README 提供不用 Docker、自定义域名/HTTPS 的文档入口。

### 3.5 前端与交互

- React Router SSR 承载：发现/首页、全部、热点、主题、日报/周报/月报、事件页、文章页、关于、Agent、模型榜等。
- 深浅色、字体切换、收藏与阅读设置保存在本机、可导入导出；收藏不跨设备同步。
- 首页包括 hero/热点条、精选时间线、筛选搜索；条目有来源、评分、专题等。
- 开源 UI 的视觉资产与源码采用 Tailwind CSS；README 的截图显示以专题信息流和报告版式为核心。

## 4. 对本项目的设计启示

保留的高价值原则：

1. **内容先于界面**：先采集、归一化、分类与排序，界面只读稳定快照；避免每次打开页面触发昂贵调用。
2. **证据可追溯**：每条都保留原文链接、DOI/PMID/NCT 等标识；预印本、在研试验与同行评议文献显式区分。
3. **面向人，也面向 Agent**：同一数据输出 HTML、RSS、JSON、纯文本索引，让阅读器与代理都能消费。
4. **明确公开读取层**：本站由 `pipeline.build_snapshot` 统一生成 `items/meta/digest`，所有页面、RSS、JSON 都只消费这些产物，不在渲染阶段改变评分或事实。
5. **失效隔离与降级**：每个信源单独 try/except，超时/重试有界；部分源异常时继续发布并在 `/about`、`data/meta.json` 标注；全失败不替换上次成功部署。
6. **编辑规则可审计**：把“什么算相关”“什么算噪声”“怎样排序”做成代码、测试和文档，而不是藏在黑箱中。
7. **长期运行要轻**：用 GitHub Actions 定时刷新完成周期性任务，Pages 负责 HTTPS 分发，减少常驻进程与权限面。

## 5. 轻量静态化时的取舍

| 维度 | 上游 AIHOT | 本站 |
|---|---|---|
| 运行环境 | 3 进程 + PG + pg-boss + Docker | 每次刷新运行一个 Python 进程，产出静态文件 |
| 模型 | 多步 LLM，可逐任务换模型、预算熔断 | 不调用任何 LLM，零 API Key 与零推理成本 |
| 语言处理 | 模型写中文标题/摘要/推荐理由/综述 | 保留英文原文题名与摘要；中文由规则模板生成“阅读提示”，结论句从摘要摘录 |
| 事件 | 向量召回 + LLM 事件关系 | DOI/PMID/arXiv/规范化标题精确合并；不做语义事件后续追踪 |
| 热度 | 独立来源计数、48h 窗口、24h 半衰期、6h 环比 | 规则证据/相关/跨源加权、24h 半衰期；仅从 AI 相关门槛记录取榜；不展示伪造的上行百分比 |
| 报告 | 日报/周报/月报，模型写总述 | 每日简报归档；跨方向领读；规则总述；不足时 72h 回看 |
| 搜索 | 服务端标题摘要/全文相关搜索 | 浏览器本地对当前快照检索（标题、摘要、方向、期刊、作者、方法） |
| 后台/账号 | 有管理员与后台 | 无写接口、无账号、无 Cookie，攻击面小 |
| 信源 | 六类、数百线上信源 | 8 个公开学术/期刊源，近期有界窗口 |
| 输出 | 网页/RSS/API/MCP/Agent 等 | 网页/RSS/分方向 RSS/静态 JSON/`llms.txt`/sitemap |

**局限**：规则分类对跨学科表述、非标准疾病名容易误分；规则热度不能代表真实科学质量或社会关注；“阅读提示”不是研究摘要翻译；有界采集不是系统评价。阈值与词典需要用标注样本持续校准。这些均已在页面“方法与信源”与日报 caveats 里向读者披露。

## 6. 结论

AIHOT 的核心不是一个漂亮的资讯页面，而是**把多源噪声变成可追溯、可编辑、可分发内容的流水线**。本项目的实现把这条流水线压缩成静态、零密钥、低运维的版本，保留多源采集、竞争分类、证据分层、跨源合并、热度、日报、RSS/JSON/Agent 读本与统一错误边界；用规则透明性换取上游 LLM 写作/语义归组能力，用 GitHub Actions + Pages 换取可长期运行的免费静态托管。
