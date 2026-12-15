# 实现架构与维护说明

## 数据流

`scripts/refresh.py` 是唯一刷新入口：

1. 读取 `state/seen.json`、`state/source_health.json` 与 `archive/digests/*.json`。
2. `ai4s.pipeline.fetch_all` 并发调用 8 个适配器（`ThreadPoolExecutor(max_workers=4)`）；每个适配器独立捕获异常、返回规范化条目。PubMed 使用宽检索、核心期刊与 12 个方向定向检索；arXiv 额外执行生物医学智能体/自驱实验室定向查询，以保障新增方向的覆盖。
3. `merge_items` 进行跨源合并：预印本/论文/期刊 RSS 按 DOI、PMID、arXiv ID、规范化标题索引；在研试验按 NCT 号。来源优先级 `pubmed > nature > clinicaltrials > medrxiv > biorxiv > arxiv`，合并保留来源列表与稳定 ID。
4. `scoring.enrich_item` 为每条记录计算：
   - `topic_id` / `topic_confidence`：4 个主题域 × 3 个方向的竞争式关键词命中；标题命中权重更高。普通方向最低分 3.5，`ai-governance` 最低 9.0、`biomedical-agents` 最低 8.0，以防止偶然词误分；不足时回退（试验→`clinical-trials`，其余→`medical-llm`）。LLM/基础模型等同时作为 `ai_methods` 跨方向标签。
   - `ai_methods`：方法词表映射（大语言模型、深度学习、图神经网络等）。
   - `study_type`：根据出版类型、标题与摘要线索识别 RCT、荟萃分析、队列、回顾性、外部验证、预印本、在研试验等。
   - `ai_relevance = clamp(30 + 8.5×min(AI命中,5) + 9×min(标题AI命中,2) + 20×方向置信度 + 试验项加成, 25, 100)`。
   - `evidence_score`：同行评议期刊基线 68，核心/高专期刊加权（最高 17/10），研究设计加成；编辑/评论/通讯等不获得研究设计加成并减 28，且不进入精选；预印本与试验设较低基线。
   - `novelty_score = clamp(100 − ageHours×1.45, 12, 100)`。
   - `editorial_score = 0.50×ai_relevance + 0.32×evidence_score + 0.18×novelty_score`。
   - `featured`：默认年龄 ≤14 天、相关 ≥52、证据 ≥60、编辑分 ≥71，编辑/评论类排除；预印本必须有临床锚点；预印本/在研试验另有年龄 ≤7 天、相关 ≥68、编辑分 ≥67 通道（预印本同样要求临床锚点）。
   - `heat_base = clamp(0.56×evidence + 0.40×relevance + 7×(source_count−1) + typeBonus, 10, 112)`，`heat = clamp(heat_base × 0.5^(ageHours/24), 0, 100)`。
   - `trend`：首次收录 ≤14 小时为 `new`；与上轮热度比变化 ≥2.5 为 up/down。
   - `summary_cn`：中文模板阅读提示；预印本/在研试验带显式限制声明。
   - `key_finding`：优先匹配结构化摘要中独立行的 CONCLUSIONS / INTERPRETATION / SUMMARY 等（兼容全大写标签内联展开）；不会把正文中“opposing conclusions.”误识别为段落；否则选明确结果动词句或首句有实质内容的句子，最长 430 字符。
5. `digest.build_digest`：取北京时间当天首次收录记录；不足 4 条时合并近 72 小时回看池，并设置 `fallback_used=true`，不把旧记录算作今日新增。领读先取第一名，再从不同方向各取最优；延展覆盖更多方向，最多 8 条。
6. `publish.publish` 写 `dist/`：静态壳、`data/meta.json`、`items.json`、`digests.json`、`digest.json`、`digests/<date>.json`、`feed.xml`、`feeds/<topic>.xml`、`llms.txt`、`sitemap.xml`、`robots.txt`、`.nojekyll`。
7. `save_state_and_archive` 写小状态与 `archive/digests/`，同时把当天及最近 120 期快照写进 `dist/data/digests/`。

## 静态站点前端

- `web/index.html`：静态应用壳（侧栏、顶部玻璃栏、移动端五项 Tab Bar、搜索弹层、noscript）。
- `web/assets/theme-init.js`：首屏前根据 localStorage/系统偏好设置 `data-theme`，避免闪烁。
- `web/assets/app.css`：iOS 风格设计系统（CSS 变量、玻璃材质、圆角、渐变 Hero、动效与响应式断点 1180/1024/820/640/370、深色、reduced-motion、print）。二次精修提高了正文对比度（`--text-3` 在浅色/深色下均达到 WCAG AA），顶部栏/底部 Tab Bar 采用近乎不透明的磨砂底并加底部渐隐遮罩；详情页在移动端隐藏 Tab Bar、显示固定“阅读原文/收藏”Dock；页面标题使用平衡换行并降低移动端字号；桌面精选改为“主卡 + 两张紧凑卡”的编辑式 Grid，手机改为横向 Snap 卡片。
- `web/assets/app.js`：无框架的 hash 路由 SPA（不调用外部模型/接口）：
  - 路由：`#/`、`#/all`、`#/topics`、`#/topic/<id>`、`#/hot`、`#/daily[/<date>]`、`#/bookmarks`、`#/about`、`#/item/<id>`。
  - 数据加载：`data/meta.json` 先取 `data_version`，带版本查询参数并行取 `items.json`、`digests.json`、`digest.json`，`cache: no-store` 避免旧版本。
  - 所有动态文本经过 HTML 转义；外链仅允许 `http/https` 协议并带 `noopener noreferrer`。
  - 语义与无障碍：卡片使用真实标题链接而非 `role=link` 包裹按钮；分段器分组使用 `aria-pressed`；导航设置 `aria-current`；搜索弹层设置背景 `inert`、焦点陷阱并恢复焦点；页面标题语言 `lang=en` 标注英文题名/摘要。
  - 收藏：localStorage key `ai4s-bookmarks-v1`；跨标签页通过 `storage` 事件同步。
  - 搜索：客户端缓存索引字段，多 token AND 匹配与加权排序。
  - 服务工作者 `web/sw.js`：同源 GET 网络优先、成功响应复制到缓存，离线回退；不缓存跨域、不拦截非 GET。
  - 静态版本轮询：页面可见且已加载 15 分钟以上时尝试重新拉取；每 30 分钟比较 `data_version`，有更新则提示并重载数据。
- `manifest.webmanifest` 与 `web/assets/icon*.png`、`icon.svg`、`apple-touch-icon.png`：PWA 安装与 iOS 主屏图标。

## GitHub Actions 工作流

`.github/workflows/refresh.yml`：

- 触发：推送到 `main`（限相关路径）、`schedule: "23 */3 * * *"`、`workflow_dispatch`。
- 权限：`contents: write`（提交状态）、`pages: write`、`id-token: write`。
- 并发组 `ai4s-medicine-pages`，不取消正在进行的运行，避免两次部署交错。
- Build 作业：
  1. checkout、Python 3.12、`pip install -r requirements.txt`
  2. `python -m unittest discover ...`
  3. `python scripts/refresh.py`
  4. 验证 `dist/index.html`、`data/meta.json`、`items.json`、`digest.json`、`feed.xml` 存在且非空，`items` 总数 >0
  5. 将本次 `state/` 与 `archive/` 暂存到 `/tmp/ai4s-state`；`git fetch origin main`、`git reset --hard origin/main`，恢复新生成的状态与归档；`git add -f state archive`；有变化则以 `github-actions[bot]` 提交并推送。
  6. 上传 `dist` 为 Pages artifact。
- Deploy 作业：`actions/deploy-pages@v4` 发布到 `github-pages` 环境。

状态冲突安全：手动 rerun 旧运行时仓库可能已有状态文件；先保存本次生成物，重置到最新 `main`，再恢复生成物并提交，避免 add/add 冲突。本地 `state/`、`archive/` 在 `.gitignore` 中，CI 用强制添加维护为跟踪文件。

## 测试与 QA

- 单元测试（`tests/test_core.py`，14 项）：12 个方向、4 主题域 × 3 的均衡结构、领域分类、重排后的两个新方向、AI 相关性门槛、修正/撤稿标题过滤、编辑评论不入选、跨源合并、快照构建、结构化摘要结论句抽取（含正文 “conclusions.” 回归）、日报 72 小时回退不计新增、RSS XML 可解析、first_seen 跨轮保持。
- 浏览器 QA（本地开发脚本，不随仓库跟踪）：headless Chromium + CDP，在 1440×1000 与 390×844 两个视口测试首页、搜索、详情、收藏、全部筛选/排序、方向地图、方向详情、热点、日报、关于、深色切换；检查 console error、页面级横向溢出与移动端关键布局（详情 Tab Bar 隐藏 / Dock 显示），并生成截图。
- 无障碍 QA：axe-core 4.10.3 在工作台多路由扫描（16 个视图：桌面+移动的首页、全部/主题、热点、日报、详情、关于、搜索等）。已修复导航渐隐遮挡、小字对比度、榜单名次颜色、空状态标题层级后全部通过。
- 本地网络限制：本次本地环境对 NCBI/arXiv/ClinicalTrials.gov/bioRxiv 部分 HTTPS 连接出现 SSL EOF；已验证在 GitHub Actions Ubuntu runner 上 8 个适配器全部成功。本地预览使用 CI artifact 数据通过同一套 `build_snapshot/publish` 重建，不改变线上抓取逻辑。

## 已知边界

- GitHub 计划任务非实时 SLA；更新间隔为“每 3 小时尝试”，静默或延迟属平台行为；`state/heartbeat.json` 帮助判断最后成功时间。
- 学术源返回窗口有限，源站自身修订/撤稿不会即时同步到已发布历史日报；建议把日报当作当期快照而非系统综述。
- 规则分类和评分未经专家标注集校准；正式运营前应抽样评估准确率并调整 `taxonomy.py` / `scoring.py`。
- 文章摘要较长时详情页为完整公开摘要；没有转载全文或绕过付费墙。
- 历史日报引用旧条目时若不在当前 `items.json`，会直接链接原始来源而非本站详情页。
