# basketikun/chatgpt2api

- 来源 URL: https://github.com/basketikun/chatgpt2api
- 采集方式: web_fetch https://raw.githubusercontent.com/basketikun/chatgpt2api/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 对 ChatGPT 官网能力逆向封装的 OpenAI 兼容图片 API/代理（Go 编写，高并发、空闲约 25MB）；兼容 /v1/images/generations、/v1/images/edits、/v1/audio/speech、/v1/audio/transcriptions、面向图片的 /v1/chat/completions 与 /v1/responses、/v1/models；在线创作台（对话/联网搜索/生图/编辑/语音）；号池管理（自动刷新邮箱/额度、失效剔除、限流检查、密码重登、全局/账号代理、WARP/FlareSolverr）、四种导入方式（本地 CPA JSON/远程 CPA/sub2api/access_token）。
- 用法要点: `git clone` + `docker compose up -d`；面板 `http://localhost:3000`、API `/v1`；`config.yaml` 设 api-key 或 `.env` 的 CHATGPT2API_AUTH_KEY；本地 `go run .`；前端在 web/ 免构建；Bearer 认证。
- 限制: 逆向接口，账号有封禁风险（README 明确警示勿用重要账号）；Codex 画图仅 Plus/Team/Pro；n 限 1-4；部分接口仍在测试（stream）；仅供学习研究非商业。
- 验证状态: ok（README 抓取成功，HTTP 200）