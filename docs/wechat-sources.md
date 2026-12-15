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
- 腾讯技术工程（wechat_tencent_tech）
- 字节跳动技术团队（wechat_bytedance_tech）
- 阿里技术（wechat_alibaba_tech）
- 小米技术（wechat_xiaomi_tech）
- Datawhale（wechat_datawhale）
- 上海器审（wechat_shanghai_device，医疗器械监管）
- 阿司匹林42195米（wechat_aspirin，医学科普）
- 胡大一大夫（wechat_cardio，心血管临床）

账号选择逻辑：科技类账号需经过 AI 相关性与科研语境过滤；医学健康 / 监管类账号按医学语境审核，允许非 AI 的临床与监管资讯进入独立的微信公众号资讯层。所有公众号内容都不进入研究精选、日报或热度榜，并可随普通资讯一起去重、翻译和展示。

说明：Wechat2RSS 是第三方公共服务，可用性和收录延迟取决于该服务；如账号停止更新或服务不可用，来源健康检查会显示异常并在后续定时运行自动重试。药明康德、生物世界、医药魔方、智药局、动脉网、百济神州等生物科技公司号目前不在公共 Wechat2RSS 列表中，需自建采集器或先向 Wechat2RSS 提交收录申请；在取得公开稳定入口前不伪造其内容。
