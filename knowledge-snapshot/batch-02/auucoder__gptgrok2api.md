# auucoder/gptgrok2api

- 来源 URL: https://github.com/auucoder/gptgrok2api
- 采集方式: web_fetch https://raw.githubusercontent.com/auucoder/gptgrok2api/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 自托管 GPT 与 Grok 统一网关，把订阅账号能力转为 OpenAI 兼容 API（/v1 chat/completions、responses、messages、images/generations、images/edits、grok videos）；账号池/分组/额度刷新/自动恢复、代理与 WARP/Privoxy/FlareSolverr 出口、注册中心（临时邮箱/GPTMail/Outlook Token/Microsoft Alias/iCloud Privacy Mail）、内置 Captcha Solver（有头 CloakBrowser/Chromium 处理 Turnstile）、管理控制台、多存储后端（JSON/SQLite/PostgreSQL/Git）。
- 用法要点: Docker Compose 部署（`docker compose up -d --build`），控制台 `http://127.0.0.1:3000`、API `/v1`；Bearer 认证 `CHATGPT2API_AUTH_KEY`；WARP 编排 `docker-compose.warp.yml`；基于 yukkcat/chatgpt2api 二开。
- 限制: 依赖上游订阅账号与网络出口；涉及逆向接口，账号有封禁风险；Turnstile/打码依赖本地 solver 与浏览器资源；部分能力需 Plus/Team/Pro 订阅。
- 验证状态: ok（README 抓取成功，HTTP 200）