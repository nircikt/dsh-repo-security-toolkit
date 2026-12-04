# autoscrape-labs/pydoll

- 来源 URL: https://github.com/autoscrape-labs/pydoll
- 采集方式: web_fetch https://raw.githubusercontent.com/autoscrape-labs/pydoll/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 基于原生 CDP 的 Python 浏览器自动化（无 WebDriver/驱动进程），同步+异步双 API；指纹注入（apply_fingerprint，覆盖 UA/Client Hints/navigator/WebGL/canvas/屏幕/字体/时区/语言并穿透 Worker）、人类化鼠标（贝塞尔曲线/Fitts 定律）、Cloudflare Turnstile 处理、Shadow DOM/closed root、跨域 iframe、Pydantic 结构化抽取、HAR 录制、请求拦截/监控、Playwright 兼容层（改一行 import）。
- 用法要点: `pip install pydoll-python`（需 Python>=3.10 + 本机 Chrome/Edge）；`from pydoll import Chrome` 异步 / `from pydoll.sync import Chrome` 同步；`tab.apply_fingerprint(...)` 在导航前调用；`tab.extract_all(Model)` 抽取；Playwright 脚本改 `from pydoll.playwright.sync_api import sync_playwright`。
- 限制: 单人维护，发布/回复较慢；指纹需自备（仓库不生成/不附带）；网络层 TLS/HTTP2 指纹不可伪造；headless 下 Turnstile 仍研究中；Playwright 兼容层不含 expect/fixtures/tracing/test runner。
- 验证状态: ok（README 抓取成功，HTTP 200）