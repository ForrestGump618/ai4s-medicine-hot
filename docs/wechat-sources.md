# 微信公众号信源接入

微信公众号没有官方 RSS/API。本站通过公开的 Wechat2RSS 镜像（https://wechat2rss.xlab.app/list/all/）读取第三方转出的公开 RSS，不直接抓取 `mp.weixin.qq.com` 页面，也不经过登录或绕过验证。每条内容保留原文链接并标记来源为“微信公众号”。

当前接入的公开账号（每个账号每轮最多取最近 21 天内 6 条）：

- 机器之心（wechat_jiqizhixin）
- 量子位（wechat_qbitai）
- 新智元（wechat_aiera）
- PaperWeekly（wechat_paperweekly）
- 集智俱乐部（wechat_swarma）
- 我爱计算机视觉（wechat_cv）
- 夕小瑶科技说（wechat_xiaoyao）

账号选择逻辑：优先 AI / AI for Science / 研究解读类账号；进入资讯层需经过 AI 相关性与医学科研语境过滤，仍不进入研究精选、日报或热度榜。公众号文章会随下一次刷新归档，并可按普通资讯一起去重、翻译和展示。

说明：Wechat2RSS 是第三方公共服务，可用性和收录延迟取决于该服务；如账号停止更新或服务不可用，来源健康检查会显示异常并在后续定时运行自动重试。医疗监管/纯临床科普账号（如上海器审、胡大一大夫）未加入，因为它们当期内容大多不是 AI 相关；保留在候选中，后续可通过同一适配器配置接入。
