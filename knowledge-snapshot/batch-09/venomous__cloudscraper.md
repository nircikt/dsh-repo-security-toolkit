# venomous/cloudscraper

- 来源: https://github.com/venomous/cloudscraper
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: 增强版 cloudscraper（Python），绕过 Cloudflare 反爬 IUAM 页。支持 v1/v2/v3 JS VM 挑战与 Turnstile；JS 解释器 js2py(默认)/nodejs/native/V8/ChakraCore；代理轮换（sequential/random/smart）、隐身模式（人类化延迟/随机头）、浏览器指纹（chrome/firefox，平台/移动/桌面过滤）、Brotli、第三方打码（2captcha/anticaptcha/CapSolver/CapMonster/deathbycaptcha/9kw/return_response）、PyInstaller 兼容、get_tokens/get_cookie_string 集成。
- 用法: `pip install cloudscraper`；`scraper = cloudscraper.create_scraper(...); scraper.get(url)`；参数 interpreter/delay/enable_stealth/rotating_proxies/captcha/browser/debug。
- 限制: MIT；Python 3.8+；Cloudflare 持续变化可能失效；须同 UA+同代理一致性；仅供研究。
- 验证: raw HEAD 200。