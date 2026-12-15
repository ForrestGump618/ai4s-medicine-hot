# 读者评论（GitHub Issues）

- 文章详情页底部使用开源组件 Utterances：每条评论保存为公开仓库 `ForrestGump618/ai4s-medicine-hot` 中的一个 GitHub Issue 及其回复，数据不经过本站服务器。
- 评论区按文章英文原标题映射，同一篇文章的讨论稳定归到同一个 Issue；切换中文翻译不会丢失评论。
- 评论区卡片沿用全站的纯白表面、细边线、20px 圆角与轻阴影；Utterances iframe 使用 `github-light` / `github-dark` 随站内主题同步，不加载第三方分析脚本。
- 懒加载：评论区接近视口时才加载脚本，不拖慢文章首屏。无 JavaScript 或加载失败时保留 GitHub Issues 入口。
- 读者使用 GitHub 账号登录后即可写入评论、回复和反应；评论审核与删除由 GitHub Issues 权限管理。

## 启用写入的一次性设置

在 GitHub 上安装 [Utterances app](https://github.com/apps/utterances) 到本仓库（只需管理员操作一次）。安装后无需任何客户端密钥、数据库或服务器；即使未安装，阅读已有讨论和跳转 GitHub Issues 仍可用。
