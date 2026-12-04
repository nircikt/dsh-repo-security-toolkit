# cita-777/metapi

- 来源 URL: https://github.com/cita-777/metapi
- 采集方式: web_fetch https://raw.githubusercontent.com/cita-777/metapi/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 中转站的中转站（元聚合层），把多个 New API/One API/OneHub/DoneHub/Veloera/AnyRouter/Sub2API 等聚合为单入口单 Key；OpenAI/Claude 兼容下游格式（Responses/Chat/Messages/Completions/Embeddings/Images/Models/Files，SSE 自动转换）；智能路由（成本40%/余额30%/使用率30% 加权、自动发现模型、失败冷却与重试）、多平台适配器、账号/Token 管理（四级健康状态、加密存储、自动续签）、模型广场、自动签到（cron）、余额管理、五渠道告警、数据看板、操练场；单 Docker 容器 + 外接 MySQL/PostgreSQL，amd64/arm64。
- 用法要点: Node22.15+/TS5.x；Docker Compose（镜像 `1467078763/metapi:latest`，端口 4000，卷 `./data`/`./runtime`，环境 `AUTH_TOKEN`/`PROXY_TOKEN`/`CHECKIN_CRON`/`BALANCE_REFRESH_CRON`）；访问 `http://localhost:4000` 用 AUTH_TOKEN 登录；本地 `npm install` → `npm run db:migrate` → `npm run dev`。
- 限制: 必须修改默认 AUTH_TOKEN/PROXY_TOKEN；体验站为公共环境勿填真实密钥；余额/Token 能力依上游接口而定（OrcaRouter/Cheaper Inference 无余额与 Token 管理）；MIT。
- 验证状态: ok（README 抓取成功，HTTP 200）