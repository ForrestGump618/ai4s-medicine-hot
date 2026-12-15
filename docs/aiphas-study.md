# aiphas.ai 研究与整合记录

研究对象：https://aiphas.ai/#discover （公开前端、CSS、JS 配置；仅学习设计思路与公开 RSS 上游，不复制其数据或页面代码）。

## 设计与交互

- 近白背景 `#f6f7f9`、纯白卡片、细边框 `#e3e7ee`，阴影只做极轻的层级提示。
- 单一青绿色强调色，领域色只用于小面积标签。
- 拉丁标题偏衬线，正文无衬线；封面与标题区留白大。
- 首页是“头条 + 副栏 + 今日速览 + 通栏首卡 + 两列卡片”的编辑型新闻布局。
- 交互克制：暗亮双主题、页面阅读进度条、回到顶部、搜索浮层、自动头条轮播、分类标签、收藏、语言切换。

本站采用的转译原则：去掉环境光斑、玻璃拟态、强渐变和大阴影；改用近白底、纯白卡片、细边线、少量阴影；保留轨道色和品牌深色概览条。

## 35 个公开 RSS 信源

其中 33 个可直接接入，2 个源站返回 403（Cell、FierceBiotech），仍通过 PubMed / OpenAlex 间接覆盖其论文。

直接接入清单（本站 source id）：

- 顶级/高影响力期刊：Nature（nature_main）、Nature Biotechnology（nature_biotech）、Nature Methods（nature_methods）、Nature Medicine（nature_medicine）、Nature Genetics（nature_genetics）、Nature Neuroscience（nature_neuroscience）、Nature Chemical Biology（nature_chemical_biology）、Nature Machine Intelligence（nature_machine_intelligence）、Science（science_main）、NEJM（nejm）、Lancet Digital Health（lancet_digital_health）、Nature Communications（nature_communications）、Nature Computational Science（nature_computational_science）、Communications Biology（communications_biology）、eLife（elife）、PLOS Computational Biology（plos_computational_biology）、PLOS Biology（plos_biology）
- 预印本：bioRxiv Bioinformatics / SynBio / Neuroscience / Genomics / Systems Biology / Cell Biology / Immunology / Cancer Biology、medRxiv Health Informatics（9 个方向 feed）
- 资讯：STAT News（statnews）、ScienceDaily Biochemistry（sciencedaily_biochemistry）、Endpoints News（endpoints_news）、GEN（gen_news）、BioPharma Dive（biopharma_dive）、The Scientist（the_scientist）、MIT Technology Review Biotechnology（mit_tech_review_biotech）

## 功能对照

| aiphas.ai 功能 | 本站状态 |
|---|---|
| 8 大领域分类 | 已有更细的 12 个医学 AI 研究方向，3 个板块 |
| 35 个 RSS 信源 | 33 个直接接入；其余 2 个通过索引间接覆盖 |
| 每 30 分钟刷新 | GitHub Actions 触发式采集，通常更快，按来源容错 |
| 标题中文速读 / 原文切换 | 本站保留英文原文题名与摘要；翻译能力见下文，尚未默认生成中文标题 |
| AI 标记 | 已有 AI 方法、相关度、方向置信度、研究类型 |
| 全文 / 需订阅标签 | 尚未在卡片上标识开放获取状态（可由后续 RSS/Unpaywall 字段补充） |
| 搜索 / 收藏 | 已有本地搜索、本地收藏 |
| 暗 / 亮主题 | 已有 |
| 每日简报 | 已有规则化每日简报 + 历史归档；强于 aiphas 的周报静态订阅 |
| 周报邮件 | 尚未实现订阅与发信，见 GitHub 周报说明 |
| 公众号 | aiphas 自己的公众号是 AI4Invest；我们不复制其内容，只作为候选观察对象 |
| 原创解读 / 工具包 | 本站不与商业转化绑定；可把工具包作为可选导流 |

## 公众号接入的可行方式

微信公众号没有官方开放 RSS。AIHOT 的 `mp_account` 方式本质是：外部采集器抓取/接收公众号文章，再推送到自建后端的 `/api/ingest`。GitHub Pages 没有写入接口，因此要做真正的公众号采集，需要：

1. 在自有服务器部署合规的 WeChat→RSS/JSON 采集器（如获授权的 WeChat2RSS 等）或人工导出工具；
2. 输出统一 JSON（title/url/summary/published_at/account），提交到仓库 `incoming/wechat/` 或通过 repository_dispatch；
3. GitHub Actions 在构建前合并这些 JSON，仍走统一质量门槛。

候选账号（需按实际主体核实，不等同于已接入）：AI4Invest（aiphas.ai 官方号）、量子位（已有 RSS）、机器之心、药明康德、生物世界、生信技能树、医药魔方、智药局、动脉网。未配置合法采集器前不伪造公众号数据。

## 翻译实现

aiphas 的“翻译”按钮只是把中文速读切换为英文原文；真正的中文标题/摘要由其服务端在聚合阶段预先生成。本站可以复用同样思路：

1. 在 GitHub Actions 中调用任意 OpenAI 兼容 LLM；输入标题 + 摘要，输出 JSON：`{title_zh, summary_zh, key_terms}`；
2. 用文章 ID 或内容哈希做缓存（`archive/translations.json`），只翻新内容，避免每次付费；
3. 生成中文速读字段，前端提供“中文速读 / English original”按钮；
4. 没有 API Key 时保留英文原文，不影响采集；
5. 费用控制：只翻标题和 2–3 句摘要，按来源优先级分批，设置每日预算和最大条数。

## 周报发送只用 GitHub 是否可行

- 仅 GitHub Actions + Pages 可以每周自动生成周报 JSON/Markdown、归档页面和 RSS；这部分可以纯 GitHub 完成。
- 真正“发邮件到订阅者邮箱”仍需要一个邮件出口（Gmail SMTP、Resend、Mailgun、Buttondown 等）。GitHub Actions 可以作为定时器和发信执行器，但邮箱凭据必须放在 GitHub Secrets。
- 订阅收集、退订、双确认涉及接收外部请求与状态保存；纯静态 GitHub Pages 不具备后端，通常用 GitHub Issues 表单或第三方表单服务收集，再由 Actions 发信。若没有邮件服务商，只能提供周报页面/RSS/公众号推送，无法直投邮箱。

## 本站后续落地状态（2026-12-15）

- 已采用扁平、低阴影、实色表面的轻量改版，并把原本几块深色大卡片改为浅色或跟随主题的表面；
- 鼠标指针与个人博客一致，使用同一套 28px 自定义 SVG 指针和点击微环；
- 方向名称已拓宽为“分子与药物设计、基因组与单细胞多组学、药物发现与药理、医学影像与计算病理、精准诊断与生物标志物、生理监测与数字健康、临床推理与决策支持、卫生系统与健康政策”等更宽的栏目；
- DeepSeek 翻译写入可选流水线：Actions 只从 `DEEPSEEK_API_KEY` Secret 读取，默认模型 `deepseek-flash`，按内容哈希缓存到 `archive/translations.json`，每次最多新翻 12 条；没有 Secret 时自动跳过并保留英文原文；
- 周报不发送邮件；静态页面由 Actions 定时生成新数据版本，GitHub Pages 更新后浏览器轮询切换，订阅和退订表单不采集邮箱。

- 已通过 Wechat2RSS 公开镜像接入 15 个微信公众号（机器之心、量子位、新智元、PaperWeekly、集智俱乐部、我爱计算机视觉、夕小瑶科技说、腾讯技术工程、字节跳动技术团队、阿里技术、小米技术、Datawhale、上海器审、阿司匹林42195米、胡大一大夫），详见 [wechat-sources.md](wechat-sources.md)。
