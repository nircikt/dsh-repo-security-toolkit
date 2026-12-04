# ryuzakih/temp-mail-api

- 来源: https://github.com/ryuzakih/Temp-Mail-API
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:50+08:00
- 能力: TempMail（temp-mail.org）的非官方 .NET Standard API 客户端库。创建/初始化临时邮箱、读取当前邮箱、列出可用域名、改邮箱、删除换号、刷新收件箱、定时自动检查新邮件、EmailChanged/NewMailReceived 事件；内置 Cloudflare 挑战绕过（CloudflareSolverRe，可选 2captcha/AntiCaptcha），支持代理。
- 用法: `Install-Package TempMail.API`；`var client = TempMailClient.Create();` / `await TempMailClient.CreateAsync();`；`client.Inbox.Refresh()`；`client.StartAutoCheck(delay:10000)`；`TempMailClient.Create(captchaProvider: new TwoCaptchaProvider("KEY"))`。
- 限制: .NET Standard 1.3+；依赖 CloudflareSolverRe、MimeKitLite；Cloudflare 可能强制验证码需接打码平台；针对 temp-mail.org 非官方接口，网站改版可能失效。
- 验证: HTTP 200，README 含 API 用法示例与依赖列表。