# What · one’s journey

一个手机和桌面都能使用的中文播客手记。用兴趣标签、想听的节目和星级评分做规则排序，结合新闻主题推荐历史和当地生活相关单集。

- Home 提供 Apple Podcasts 搜索、单集链接、个性化推荐和新闻延伸收听。
- Memory 展示听过和想听的节目，支持评分、笔记、月度时长与 JSON 导出。
- 浏览器在本地保存未加密的个人档案，没有云端帐号。搜索和推荐会向 Apple 发送相关关键词。清除网站数据会删除本机记录。
- 新闻按关键词汇总，关联报道可能涉及同一地区的不同事件。问卷榜单为历史快照。

## 运行

在项目根目录执行 `python3 -m http.server 8000`，打开 http://localhost:8000/ 。执行 `python3 refresh.py` 可刷新新闻。

## 发布

在 GitHub 的 Settings → Pages 选择 GitHub Actions，手动运行 Daily news。工作流在推送到 main 时以及每天北京时间 08:12 计划运行。抓取不足五个主题时使用仓库内的备用新闻快照。
