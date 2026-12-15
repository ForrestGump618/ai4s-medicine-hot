# 架构与维护说明

## 数据流

`scripts/refresh.py` 是唯一刷新入口：

1. 读取 `state/seen.json`、`state/source_health.json` 与 `archive/digests/*.json`。
2. `ai4s.pipeline.fetch_all` 并发调用 30 个来源适配器（4 线程），每个来源独立重试与隔离失败，耗时从提交任务开始计时；采集后把当前线上 `data/items.json` 作为 carry-forward 合并进本轮原始记录，经去重、准入过滤与保留期裁剪后再发布，避免个别来源短暂超时导致内容减少。低置信度记录、叙述性低价值综述、更正/撤稿/评论与数据存储平台记录不进入发布快照。GitHub 精选仓库采用人工维护的 `CURATED_REPOS` 名单，记录 stars、语言、主题与最近 push 日期，`item_type=repository`；只有官方来源且标题明确属于生物医学 AI 的新闻动态进入资讯层，不能进入精选或简报：
   - 期刊/预印本：PubMed、Europe PMC、OpenAlex、medRxiv、bioRxiv、arXiv；
   - 试验：ClinicalTrials.gov v2；
   - 官方 RSS：Nature Medicine、Nature Biotechnology、npj Digital Medicine、Nature Biomedical Engineering、Nature Machine Intelligence、WHO 新闻、美国 FDA 新闻稿、Medical Xpress、STAT News。
3. `merge_items` 按 DOI、PMID、arXiv 标识、规范化标题（试验按 NCT 号）合并同一记录，保留来源列表与稳定 ID。来源优先级：PubMed > Nature 系列 > Europe PMC > OpenAlex > 官方机构 > 试验 > medRxiv/bioRxiv/arXiv。
4. `scoring.enrich_item`：
   - `topic_id`：3×4 方向竞争式分类，阈值见 taxonomy 文档。
   - `ai_methods`：从文本抽取跨方向方法标签。
   - `study_type`：同行评议研究、RCT、荟萃分析、队列、外部验证、预印本、在研试验、新闻动态等。
   - `ai_relevance = clamp(30 + 8.5×min(AI命中,5) + 9×min(标题AI命中,2) + 20×方向置信度 + 试验加成, 25, 100)`。
   - `evidence_score`：同行评议基础 64 + 期刊类别/研究设计加成；叙述性综述减 12；预印本与在研试验设较低基线。
   - `editorial_score = clamp(0.60×ai_relevance + 0.40×evidence_score)`，与系统时钟无关，避免静默刷新时分数漂移。
   - `featured`：仅同行评议论文（年龄 ≤10 天、主题置信度 ≥0.55、相关 ≥62、证据 ≥72、编辑分 ≥76，且非叙述性综述/评论）；近期预印本需满足更严格条件（年龄 ≤5 天、置信度 ≥0.62、相关 ≥78、证据 ≥54、编辑分 ≥72 且有临床锚点）；在研登记与新闻不进入精选。
   - `heat_base = clamp(0.56×evidence + 0.40×relevance + typeBonus, 10, 100)`；`heat = heat_base × 0.5^(ageHours/24)`。数据库/索引重复不增加热度或证据分。
   - `key_finding` 从结构化摘要结论段或结果句抽取，最长 430 字符；不生成泛化阅读提示。`openness`、`data_scale`、`diseases` 从摘要与元数据保守提取，仅在检测到时展示。
5. `digest.build_digest`：北京时间当天首次收录记录，不足 4 条时回看 72 小时并设置 `fallback_used`。领读先取第一名，再从不同方向各取最优；简报总长度为 8 条。**稳定性**：若新生成的简报与上期/上一轮的稳定签名相同，则复用原简报及原生成时间，使无新内容时归档不变化。
6. 版本号：`YYYYMMDD-` + 内容哈希（items 的稳定字段、abstract 哈希、简报选中 ID/标题/概览），不含当前时钟、热度衰减或 `last_seen_at`。无新内容时 `data_version` 保持不变。
7. `save_state_and_archive`：只向 `seen.json` 追加首次出现的 ID；已有条目保持稳定（保留 `first_seen`、`last_heat` 等），60 天/2500 条上限清理；无变化时不重写 `seen.json`。
8. `save_state_and_archive` 同时维护 `archive/research_history.json`（长期研究目录，按 ID 增量追加紧凑元数据，既有记录不随轮询变动）。
9. `publish.publish`：写 `dist/data/*.json`、`feeds/*.xml`、`feed.xml`、`llms.txt`、sitemap、robots、`.nojekyll`，复制 `web/`；`refresh.py` 再把长期目录复制到 `dist/data/research-history.json`。

## 浏览器数据更新

- 首次加载：取 `data/meta.json`，再按 `data_version` 并行取 items/digests/digest。
- 每 60 秒（`checkForUpdate`）：页面不可见或正在刷新时跳过；带时间戳查询参数请求 `meta.json`；若 `data_version` 未变则直接结束，不读取大文件、不重绘。
- 版本变化时：完整拉取新快照到局部变量，再一次性 `applySnapshot`；只有失败时继续保留旧状态。
- 无干扰策略：如果正在输入、搜索面板打开、处于详情页或 `scrollY > 160`，仅更新内存数据不重绘当前 DOM；否则 `render({silent:true})`：临时关闭 `.view-enter` 动画，保存/恢复滚动位置，不弹提示、不显示 loading/骨架。下一次导航自然使用新数据。
- 手动刷新按钮：立即请求新元数据，静默重绘并保留滚动，最后给出一次轻量 toast。
- 已移除旧的 `visibilitychange` 自动重载与 30 分钟自动重绘；Service Worker 明确不缓存 `/data/` 请求。

## GitHub Actions 调度

- cron `*/5 * * * *`（GitHub Actions 平台最短调度约 5 分钟；可能因平台高峰延迟）。
- Build 作业：单元测试 → `refresh.py` → 校验 dist → 仅当 `state/seen.json` 或 `archive/` 相对 HEAD 改变时提交并推送（不提交每个常规刷新的 heartbeat）；若有变化，连同 source_health/heartbeat 一起提交。
- 部署决策：push 与 `workflow_dispatch` 总是部署；schedule 仅当材料有变化时上传 Pages artifact 并部署，避免无意义的 Pages 构建。
- 状态冲突：临时保存本轮的 state/dist 相关数据，fetch+reset 到最新 main，再恢复本轮生成物，避免并发/重跑冲突。

## 前端

- `web/index.html`：蓝色 iOS 玻璃风格壳层：浮动玻璃侧栏、玻璃顶栏、移动底部导航、搜索、主题、刷新；Hero 使用“医学 AI 研究索引”标题，不使用口号。
- `web/assets/app.css`：原生系统字体与 iOS 感圆角、半透明玻璃层、环境渐变光、浮动侧栏、右侧速览栏、响应式断点、深色主题、`reduced-motion`、打印样式；隐藏英文装饰 kicker。
- `web/assets/app.js`：无框架 hash 路由 SPA；所有动态文本转义；只允许 http(s) 外链；收藏保存在 localStorage；搜索面板设置背景 `inert`、焦点陷阱、键盘快捷键；移动底部导航与详情页底部操作条。
- `manifest.webmanifest` + `assets/icon-*.png/svg`：PWA 元数据与图标；`sw.js` 网络优先缓存静态壳，不缓存数据。

## QA

- 单元测试 22 项：分类、稳定性（无操作刷新版本、seen、简报不变）、评论/仓库记录排除、重复索引不增加热度、摘要结论句回归、日报 72h 兜底与不凑数、研究属性提取、RSS 可解析、首次发现保持；另覆盖原始研究信号、低价值标题与期刊层级防误判。
- 浏览器 QA：1440×1000 与 390×844；搜索、收藏、筛选/排序、方向、热度、简报、说明、深色、详情 Dock；0 console error，0 页面级横向溢出。
- axe-core 4.10.3：16 个桌面/移动视图全部通过。
- 文本碰撞/布局检查：1920/1440/1280/1024/768/390/375 以及 80%/125%/150% 缩放等效宽度 2400/1536/1280/960 × 9 个路由，结果为 0；搜索输入框去除 UA 边框并保留 `:focus-within` 聚焦指示。
