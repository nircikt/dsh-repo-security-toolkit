# deanxv/coze-discord-proxy

## 元数据
- **仓库**: deanxv/coze-discord-proxy
- **区间**: batch-03 第 92 个（84–125）
- **来源**: https://raw.githubusercontent.com/deanxv/coze-discord-proxy/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: 未在 README 声明

## 能力
- 代理 Discord 对话 Coze-Bot，以 API 形式请求 GPT4 模型，提供对话、文生图、图生文、知识库检索等功能（中文 README，有英文版）。
- OpenAI 兼容接口：
  - `v1/chat/completions` 对话接口，支持流式返回、对话隔离。
  - 文生图 `dall-e-3`（`v1/images/generations` 与 chat 接口内）。
  - 图生文/图改图/文件生文（按 GPT4V 请求格式，支持 `url` 或 `base64`，可指定 `discord-channel`）。
- 支持创建 Discord 分类/频道/线程；每日 9 点定时任务自动活跃机器人。
- 负载均衡：多 Discord 用户 `Authorization`（环境变量 `USER_AUTHORIZATION`，逗号分隔）做请求负载均衡；多 Coze 机器人做响应负载均衡（通过 `PROXY_SECRET`/`model` 指定，`data/config/bot_config.json`）。
- 完美适配 NextChat、one-api、LobeChat 等对话面板；自带 Swagger 接口文档 `/swagger/index.html`。
- 环境变量丰富：`PORT`、`SWAGGER_ENABLE`、`ONLY_OPENAI_API`、`CHANNEL_ID`、`PROXY_SECRET`、`DEFAULT_CHANNEL_ENABLE`、`ALL_DIALOG_RECORD_ENABLE`、`CHANNEL_AUTO_DEL_TIME`、`COZE_BOT_STAY_ACTIVE_ENABLE`、请求超时、`REQUEST_RATE_LIMIT`、`USER_AGENT`、Telegram 通知、`PROXY_URL` 等。

## 用法
1. Discord 开启开发者模式，创建服务器/频道并复制 ID；Discord 开发者平台创建 COZE-BOT（记录 token 与 id）与 CDP-BOT（记录 token），赋予 Administrator 权限并邀请进服务器。
2. 从 Discord 频道消息接口 header 获取 `Authorization`（USER_AUTHORIZATION）。
3. Coze 官网创建 bot，发布到 Discord 填 COZE-BOT token。
4. Docker Compose 部署（镜像 `deanxv/coze-discord-proxy:latest`，端口 7077）或 Docker/Render/Zeabur，配置上述环境变量。
5. 集成 NextChat/one-api：填接口地址与 API-Key（`PROXY_SECRET`）。

## 限制
- 依赖 Discord 用户授权与 Coze bot，受 Coze 订阅次数限制（每用户 24h 内调用次数有限制）；靠多用户/多机器人叠加次数与负载均衡。
- 需要自备 Discord 账号与 Coze 机器人，涉及第三方平台条款。
- 默认 `DEFAULT_CHANNEL_ENABLE`/`ALL_DIALOG_RECORD_ENABLE` 等设置会影响会话隔离与上下文，README 提示慎用。
- 镜像不可拉取时可用 `ghcr.io/deanxv/coze-discord-proxy`；部分平台（Zeabur）多机器人配置需参考 issue #30。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未部署实测。
