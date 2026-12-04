# atubodad/playwright_stealth

- 来源 URL: https://github.com/atubodad/playwright_stealth
- 采集方式: web_fetch https://raw.githubusercontent.com/atubodad/playwright_stealth/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 从 puppeteer-extra-plugin-stealth 移植的 Playwright 反检测插件（作者标注 Not perfect）。stealth_sync / stealth_async 对 page 注入反检测补丁，支持 chromium/firefox/webkit。
- 用法要点: `pip install playwright-stealth`；同步 `from playwright_stealth import stealth_sync; stealth_sync(page)`；异步 `from playwright_stealth import stealth_async; await stealth_async(page)`；在 page.goto 前调用。
- 限制: 移植自 puppeteer 版、不完美；覆盖度不及原版；需 Playwright 环境。
- 验证状态: ok（README 完整抓取）