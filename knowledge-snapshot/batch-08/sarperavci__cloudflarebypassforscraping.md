# sarperavci/cloudflarebypassforscraping

- 来源: https://github.com/sarperavci/cloudflarebypassforscraping
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:50+08:00
- 能力: 绕过 Cloudflare 抓取的服务器（v3.0）。DrissionPage 驱动的无头 Brave 浏览器池、每请求代理（HTTP/HTTPS/SOCKS，无需重启浏览器）、更快 Turnstile 求解、`/fetch` 文件端点、可选 `x-auth-token` 鉴权、轻量 Docker。三种用法：`/cookies` 生成 cf_clearance cookie+UA、`/turnstile` 生成 Turnstile token、镜像模式（任意路径 + `x-hostname` 头，透明代理并回原响应，模拟 Chrome TLS/JA3 指纹）。
- 用法: `docker run -p 8000:8000 ghcr.io/sarperavci/cloudflarebypassforscraping:latest`；`curl "http://localhost:8000/api/data" -H "x-hostname: cf-protected-website.com"`；`curl "http://localhost:8000/cookies?url=https://protected-site.com"`；可加 `proxy`/`x-proxy` 走自有代理。
- 限制: 面向抓取绕过 Cloudflare；须合规使用并自备代理；cookie 与 UA 必须成对使用；交互式 Turnstile 在 shadow DOM 内点击。
- 验证: HTTP 200，README 含 quick start、三端点与文档链接。