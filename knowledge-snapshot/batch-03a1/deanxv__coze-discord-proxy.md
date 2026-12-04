# deanxv/coze-discord-proxy

- 来源 URL: https://github.com/deanxv/coze-discord-proxy
- 采集方式: raw HEAD README — `https://raw.githubusercontent.com/deanxv/coze-discord-proxy/HEAD/README.md` (HTTP 200)
- 采集时间: 2026-12-04T08:05:00+08:00
- 能力: 代理 Discord 对话 Coze-Bot，把 GPT4 模型能力以 API 形式提供：对话、文生图、图生文、知识库检索。能力：完美适配 NextChat / one-api / LobeChat 等对话面板；对话隔离；流式返回；创建 Discord 分类/频道/线程；OpenAI 对齐接口 `v1/chat/completions`（含 `dall-e-3` 文生图、按 GPT4V 格式的图生文/图改图/文件生文，支持 `url` 或 `base64`，可指定 `discord-channel`）；`v1/images/generations`（dall-e-3）；每日 9 点定时活跃机器人；多 Discord 用户 `USER_AUTHORIZATION` 请求负载均衡；多 Coze 机器人响应负载均衡（`bot_config.json` 按 `PROXY_SECRET`+`model` 匹配 `cozeBotId`）；Swagger 接口文档（`/swagger/index.html`）；Telegram 通知；按 IP 速率限制。
- 用法要点: Docker Compose / Docker 部署（镜像 `deanxv/coze-discord-proxy`，端口 7077）；环境变量 `USER_AUTHORIZATION`（多个逗号分隔）、`BOT_TOKEN`、`GUILD_ID`、`COZE_BOT_ID`、`CHANNEL_ID`、`PROXY_SECRET`、`PORT`、`SWAGGER_ENABLE`、`REQUEST_RATE_LIMIT`、`USER_AGENT`、`PROXY_URL` 等；访问 `/swagger/index.html` 调试；集成 NextChat/one-api 填 BaseURL + API-Key(`PROXY_SECRET`)；多机器人在部署目录建 `data/config/bot_config.json` 后重启。
- 限制: 依赖 Coze 免费/付费订阅额度与 Discord 账号，每个 Discord 用户 24h 内调用次数有限制，需多账号/多机器人叠加；`DEFAULT_CHANNEL_ENABLE`、`ALL_DIALOG_RECORD_ENABLE`、`COZE_BOT_STAY_ACTIVE_ENABLE` 等开启会破坏会话隔离，官方推荐关闭；需自建 Discord 服务器并配置两个 bot（Coze-Bot 与 CDP-Bot）及各自权限；Docker 镜像拉取失败可用 `ghcr.io/deanxv/coze-discord-proxy`。
- 验证: README 抓取成功 HTTP 200，含功能清单、部署方式、完整环境变量表与限制说明。
- 验证状态: ok（README 抓取成功，HTTP 200）
