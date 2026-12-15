# AIHOT 信源与采集方式对照（落地方案）

## AIHOT 公开了什么

- **开源引擎**：`KKKKhazix/AIHOT`，MIT License；与线上同一引擎，但线上私有信源、运营数据、模型榜等不在开源仓库。
- **开源示范信源**：`industry/sources.json` 共 18 个 RSS 源，官方一手源标 `T1`，媒体/个人标 `T2`，全部为 `editorial` 参与模式。
- **线上产品**：有公开只读 API / RSS / MCP / Agent Markdown；匿名接口有每小时 150 次等限制，官方文档说明程序化同步更适合直接使用 JSON 接口，不建议抓 Agent 入口。

## 18 个公开 RSS：我们全部直接纳入（18/18）

我们直接读取这些公开上游 RSS，不经过 AIHOT 的数据库或聚合接口，避免二手延迟、配额和归属问题。

| AIHOT 示范源 | 层级 | 我们的来源 ID | 状态 |
|---|---|---|---|
| OpenAI News | T1 | openai_news | 已纳入 |
| Google DeepMind | T1 | deepmind_blog | 已纳入 |
| Google Research | T1 | google_research_blog | 已纳入 |
| Hugging Face Blog | T1 | huggingface_blog | 已纳入 |
| Microsoft Research | T1 | microsoft_research_blog | 已纳入 |
| NVIDIA Blog | T1 | nvidia_blog | 已纳入 |
| AWS Machine Learning Blog | T1 | aws_ml | 已纳入 |
| GitHub Blog · AI & ML | T1 | github_ai | 已纳入 |
| Mistral AI | T1 | mistral_news | 已纳入 |
| Berkeley AI Research | T1 | bair_blog | 已纳入 |
| The Verge · AI | T2 | verge_ai | 已纳入 |
| TechCrunch · AI | T2 | techcrunch_ai | 已纳入 |
| Ars Technica · AI | T2 | ars_ai | 已纳入 |
| MIT Technology Review · AI | T2 | mit_tech_review_ai | 已纳入 |
| The Decoder | T2 | the_decoder | 已纳入 |
| Simon Willison | T2 | simon_willison | 已纳入 |
| Import AI | T2 | import_ai | 已纳入 |
| Latent Space | T2 | latent_space | 已纳入 |

这些是通用 AI 来源，进入本站仍需经过“AI + 生物医学/生命科学/科研语境”过滤和资讯准入门槛；它们不能进入研究精选、每日简报或研究热度榜。

## AIHOT 的六种采集方式与我们的取舍

| 方式 | AIHOT 用途 | 能否直接使用 | 我们的实现 |
|---|---|---|---|
| RSS | 官方博客、媒体、Substack | 可以，公开且无需密钥 | 已完整纳入 18 个示范源；通用 RSS/Atom 解析、失败隔离、来源健康检查 |
| JSON 列表 | GitHub Releases 等 JSON 接口 | 可以 | 本站已有等价 JSON API 适配器：OpenAlex、OpenAlex 会议、PubMed E-utilities、Europe PMC、ClinicalTrials.gov、arXiv、GitHub REST API |
| 网页列表 | 无 RSS 的新闻页，CSS 选择器；可选 Jina 渲染 | 技术上可以，需逐站写选择器；Jina 按次计费 | 暂未启用通用网页抓取；本站优先选择 RSS/API 稳定入口 |
| X 搜索 | 按账号/关键词抓帖子 | 需第三方 SocialData key，按请求付费 | 未启用：本站当前无付费采集预算与 X 凭据 |
| 微信公众号 | 外部采集工具推送到 `mp_account` | 需外部采集工具和后端 `INGEST_TOKEN` / 写接口 | 未启用：本站是纯静态 GitHub Pages，无后端与推送端点 |
| external 推送 | 自己的脚本向 `/api/ingest/items` 推送 | 需部署 AIHOT 后端或自建接收服务 | 未启用：保持零常驻后端，降低运维与凭据面 |

## 为什么不像 AIHOT 那样使用 LLM / 向量 / 付费抓取

- 本站设计目标是零模型成本、零额外密钥、纯静态发布；LLM 写作、事件向量归组和二次打分不在当前范围。
- 我们保留 AIHOT 真正可复用的工程原则：官方源优先、来源分级、独立失败隔离、按上游字段归一化、记录来源健康、公开产物统一读取。
- 如果以后需要补 X / 公众号，建议在自有服务器增加独立采集服务，仅把规范化 JSON 产出到静态仓库；不要把抓取密钥放进 GitHub Pages。
