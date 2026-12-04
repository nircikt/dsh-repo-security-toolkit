# cxqc168-wq/gpt-register-pro

- 来源 URL: https://github.com/cxqc168-wq/gpt-register-pro
- 采集方式: web_fetch https://raw.githubusercontent.com/cxqc168-wq/gpt-register-pro/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: ChatGPT/Codex 账号自动化注册桌面控制台（Electron + Node）；串联三家接码平台（HeroSMS/Grizzly SMS/NexSMS）手机号验证、多种邮箱后端（Cloudflare Worker 临时邮箱/cloud-mail/Outlook 真实邮箱池）收码、puppeteer-real-browser 绕 Cloudflare Turnstile、OpenAI OAuth PKCE 换 Codex Session Token（含 refresh_token）；并发批量、断点续跑、代理、Token 自动刷新、Outlook 卡密池 Graph/IMAP 双模式取件；CLI 与 GUI 双模式。
- 用法要点: Node>=18 + Electron42；桌面版下载 Release 安装（v1.0.1+ 默认授权服务 `LICENSE_GUARD_SERVER_URL` 可覆盖）；源码 `git clone` → `npm install` → `cp config.example.json config.json`（填接码 Key/邮箱/代理/chromePath）→ `npm start` 或 `node index.js 1`；模式 `--phone-only/--email/--phase2/--phase3/--phase8/--stop-after-phase2`；构建 `npm run dist[:nsis|:msi|:portable]`；产物 accounts.json/username.json/tokens/shibai.json。
- 限制: AGPL-3.0（网络服务亦须开源）；需接码/邮箱/代理等外部资源与激活授权；Token 含 refresh_token 需妥善保管；勿提交真实密钥。
- 验证状态: ok（README 抓取成功，HTTP 200）