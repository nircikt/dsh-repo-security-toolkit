# o4oren/ad-hoc-email-server

- 来源: https://github.com/o4oren/Ad-Hoc-Email-Server
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/o4oren/ad-hoc-email-server/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:49+08:00
- 能力: Ad Hoc Email Server (AHEM)——临时/一次性邮箱服务器，接受发送到配置域名的任意邮件并按需创建邮箱，无需注册/认证；提供 RESTful API + Web 应用（Node/Angular + MongoDB）。可设 allowedDomains 防开放中继、useEnvelopeRecipients 支持转发邮件路由、JWT 鉴权、自动过期清理、附件下载、邮件/邮箱删除。
- 用法: 需 nodejs>v10、angular cli、mongodb；`npm install && npm run build:ssr`，开发 `npm run startDev`，生产 `node ahem.js`；.env 配 serverBaseUri/mongoConnectUrl/smtpPort(默认2525)/allowedDomains 等；Docker 运行映射 3000 与 25 端口；API 如 `GET /api/mailbox/{mailbox}/email`。
- 限制: 默认无认证（可加 JWT）；仅供测试/一次性邮箱用途；Apache v2。
- 验证: 文档/源码分析（仅采集 README，未部署）。