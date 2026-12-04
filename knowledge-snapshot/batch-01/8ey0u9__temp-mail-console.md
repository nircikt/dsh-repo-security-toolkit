# 8ey0u9/temp-mail-console

- 来源 URL: https://github.com/8ey0u9/temp-mail-console
- 采集方式: web_fetch https://raw.githubusercontent.com/8ey0u9/temp-mail-console/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 面向 Cloudflare Free Plan 的临时邮箱控制台，纯 Cloudflare 原生（Workers + D1 + Static Assets + Email Routing + Rate Limiting + Observability + Cron）。开箱即用防呆部署、邮件解析与规则引擎（纯文本/主题/HTML 多目标正则提取，优先首个非空捕获组，在线试跑）、发件人白名单与原文沙箱、PBKDF2 密码哈希 + 边缘限流防爆破、双语双主题、RESTful API（Bearer Token）查询、每小时 Cron 清理。
- 用法要点: 一键部署按钮（Deploy to Cloudflare Workers）自动建 D1 并部署；或本地 `npm install && npm run dev`（localhost:8787），`npx wrangler d1 create temp-email-db` 填 wrangler.jsonc 后 `npm run deploy`。Cloudflare Email Routing 将 Catch-all 或指定邮箱 Send to a Worker。API：`GET /api/emails/latest`、`GET /api/emails`、`GET /healthz`，参数 address/from/since/only_matched。
- 限制: 仅 Cloudflare 平台；选 Send to a Worker 后不再投递原收件箱（需另开全局转发）；需自设管理员密码（≥8 位）；数据库结构由 migrations 管理。
- 验证状态: ok（README 完整抓取）