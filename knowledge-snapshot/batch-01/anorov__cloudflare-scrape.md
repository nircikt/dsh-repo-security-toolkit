# anorov/cloudflare-scrape

- 来源 URL: https://github.com/anorov/cloudflare-scrape
- 采集方式: web_fetch https://raw.githubusercontent.com/anorov/cloudflare-scrape/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 绕过 Cloudflare 反机器人页（IUAM "I'm Under Attack Mode"）的 Python 模块（基于 Requests，Py2.6–3.7）。用 Node.js 解释 Cloudflare 混淆 JS 挑战以模拟浏览器；CloudflareScraper 继承 requests.Session，用法同 requests；get_tokens/get_cookie_string 返回 (cookie, user_agent) 供集成 curl 等；支持代理、延迟调整、已有 session。
- 用法要点: `pip install cfscrape`；`import cfscrape; scraper = cfscrape.create_scraper(); scraper.get(url)`；`tokens, ua = cfscrape.get_tokens(url, proxies=...)` 或 `cookie, ua = cfscrape.get_cookie_string(url)`（必须同一 UA 与 IP/代理）；`create_scraper(delay=10)` 调延迟。需 Node.js 10+。
- 限制: 仅绕过 IUAM JS 挑战，遇 reCAPTCHA 无效；Cloudflare 频繁变更可能失效需更新；Py 仅到 3.7；首次访问 sleep 5s。
- 验证状态: ok（README 完整抓取）