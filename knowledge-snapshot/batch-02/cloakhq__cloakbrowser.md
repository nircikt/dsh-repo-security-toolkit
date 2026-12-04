# cloakhq/cloakbrowser

- 来源 URL: https://github.com/cloakhq/cloakbrowser
- 采集方式: web_fetch https://raw.githubusercontent.com/cloakhq/cloakbrowser/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 源码级（C++ 108 处补丁）反检测 Chromium，Playwright/Puppeteer drop-in 替代（Python/JS/.NET）；humanize=True 人类化鼠标键盘滚动、geoip 时区/语言随代理 IP、WebRTC IP 伪装、持久 profile、扩展加载、SOCKS5/HTTP 代理内联凭据、cloakserve CDP 服务（per-seed 指纹、idle 清理、keep-profiles）、Docker；宣称通过 Cloudflare Turnstile / reCAPTCHA v3 0.9 / FingerprintJS / BrowserScan 等 50+ 检测站。
- 用法要点: `pip install cloakbrowser` / `npm install cloakbrowser playwright-core`（puppeteer 用 `cloakbrowser/puppeteer`）/ `dotnet add package CloakBrowser`；首次运行取免费 key（`cloakbrowser login` 或 `CLOAKBROWSER_LICENSE_KEY`）；`launch(headless=False, proxy=..., geoip=True, humanize=True)`；CLI `python -m cloakbrowser install/info/update/clear-cache`；Docker `cloakhq/cloakbrowser cloakserve --idle-timeout=300`；Playwright 迁移仅换 import。
- 限制: 二进制需 license key（免费 1 并发，Pro 扩容）；wrapper MIT，二进制另有 BINARY-LICENSE（禁再分发）；不解验证码、不内置代理轮换；Linux 需字体包；非 root 场景建议 Xvfb headed；检测为军备竞赛非绝对。
- 验证状态: ok（README 抓取成功，HTTP 200）