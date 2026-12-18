# 全球 AI 情报中心（免费静态版）

完全静态网页 + GitHub Actions 定时采集。无需服务器、无需 OpenAI API、无需绑定银行卡。

## iPhone 部署步骤
1. 登录 GitHub，打开 https://github.com/new
2. Repository name 填 `global-ai-intelligence`，选择 **Public**，勾选 Add a README 可不勾（本压缩包已有 README）。
3. 创建仓库后，选择 Add file → Upload files，把本压缩包解压后的**全部文件和文件夹**上传到仓库根目录，点击 Commit changes。
4. 仓库 Settings → Pages → Build and deployment → Source 选择 **GitHub Actions**。
5. 打开 Actions 标签页，若提示启用 workflows，点击启用；选择 `Update AI news` 工作流并点 Run workflow。
6. 等工作流完成后，Settings → Pages 页面会显示网站地址，通常为 `https://你的用户名.github.io/global-ai-intelligence/`。

## 自动更新
工作流每天 UTC 00:00 执行（日本时间 09:00），也可在 Actions 中手动运行。GitHub Actions 免费额度受账户与仓库政策限制，不能承诺无限或永久不变。

## 免费版能力与限制
- 使用公开 RSS 源采集新闻，不调用付费 AI API。
- 显示原始标题、来源、发布时间、摘要和原文链接。
- 网页可用 Safari 的“翻译网页”功能辅助翻译。
- 新闻来源可能限流、改版或失效；自动采集结果并非全球全网覆盖。
- 重要性仅按简单规则估算，不代表专业判断。
- 微信推送不包含在当前免费静态版中。

## 更新来源
来源列表在 `scripts/fetch_news.py` 的 FEEDS 中，可自行增删。
