# cdpdriver/zendriver

- 来源 URL: https://github.com/cdpdriver/zendriver
- 采集方式: web_fetch https://raw.githubusercontent.com/cdpdriver/zendriver/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 基于 Chrome DevTools Protocol 的异步优先、反检测网页抓取/自动化框架（nodriver 的 fork）；无 Selenium/WebDriver、真实浏览器、自动 cookie/profile 管理、智能元素查找（selector/文本/iframe，best_match）、易调试 repr、Docker 支持（zendriver-docker，Linux GPU 加速非 headless）。
- 用法要点: `pip install zendriver`；`import zendriver as zd` → `browser = await zd.start()` → `page = await browser.get(url)` → `page.save_screenshot(...)` → `browser.stop()`；文档 zendriver.dev。
- 限制: fork 自 nodriver（原仓库贡献受限、PR 积压）；反检测非绝对；Docker GPU 加速仅 Linux。
- 验证状态: ok（README 抓取成功，HTTP 200）