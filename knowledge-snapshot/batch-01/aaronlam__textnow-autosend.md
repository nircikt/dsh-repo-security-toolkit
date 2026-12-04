# aaronlam/textnow-autosend

- 来源 URL: https://github.com/aaronlam/textnow-autosend
- 采集方式: web_fetch https://raw.githubusercontent.com/aaronlam/textnow-autosend/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: TextNow 自动发短信 Node 应用，通过 Puppeteer API 自动向任意号码发送消息。支持 GitHub Actions 每小时触发、多用户（用 | 分隔）、cookies 自动登录、可选 2captcha token 自动解 hCaptcha。
- 用法要点: 方式一 GitHub Actions：Fork → 配置 secrets（TEXTNOW_USERNAME/TEXTNOW_PASSWORD/TEXTNOW_COOKIES(base64)/TEXTNOW_RECIPIENT/TEXTNOW_MESSAGE/CAPTCHA_TOKEN，多用户用 | 分隔）→ 允许 actions → 每小时自动触发。方式二服务器：`git clone` → 改配置 → `npm install && npm start`。取 cookies：Chrome 登录 textnow.com → EditThisCookie 导出 → base64 编码。
- 限制: 依赖 TextNow 账号与 cookies；cookies 需 base64 且与用户名配套；默认收件人 (726) 666-0002 / 默认消息 "auto-send message"；依赖 Puppeteer/Chrome。
- 验证状态: ok（README 完整抓取）