# daijro/camoufox

- 来源 URL: https://github.com/daijro/camoufox
- 采集方式: raw HEAD README — `https://raw.githubusercontent.com/daijro/camoufox/HEAD/README.md` (HTTP 200)
- 采集时间: 2026-12-04T08:05:00+08:00
- 能力: 开源反检测浏览器（定制 Firefox 构建），面向网页抓取与 AI agent。每次启动从 fpgen（真实流量设备分布）绘制一套内部一致的设备身份，浏览器在 **C++ 层**应答 `navigator`/`screen`/WebGL/fonts/audio/WebRTC，页面看到的是原生值而非 JS 覆盖；Playwright 经 **Juggler** 协议驱动，自动化代码跑在页面看不见的隔离世界；`navigator.webdriver=false`、可信自动化事件、真实粘贴、鼠标/滚轮事件拟人化（`humanize=True`，底层 myuri）。支持每上下文独立身份 `NewContext()`、`proxy=..., geoip=True` 使时区/语言/地理位置/WebRTC IP 匹配出口 IP、Canvas/WebGL 真实像素、反检测、debloat（去遥测）、uBlock Origin 默认内置、加载提取的插件、远程 `launch_server()`。构建：`browser/` 补丁 + additions + 设置 + `make dir/bootstrap/build/package`，`multibuild.py` 跨平台构建，Docker 构建器。
- 用法要点: `pip install -U "camoufox[geoip]"` → `camoufox fetch`；Python `from camoufox.sync_api import Camoufox`，`with Camoufox(headless=True) as browser: page = browser.new_page(); page.goto(url)`；异步 `AsyncCamoufox`；Node `npm install camoufox playwright-core` + `npx camoufox fetch`。可选 `humanize=True`/`myuri(...)`、`NewContext(browser, os=..., proxy=...)`、`canvas_noise`、`block_webrtc` 等。浏览器构建：`cd browser && make dir && make bootstrap && make build && make package-linux`。
- 限制: 只提供 Firefox 身份，检测 SpiderMonkey 行为的 WAF 无法伪装成 Chromium；反检测不保证不被识破，需上报 detection report；仍依赖代理出口；构建仅支持 Linux 原生（Windows/macOS 交叉编译，WSL 不可用）；驱动代码在 CamouBrowser/camoucore，本仓库只构建浏览器本体。
- 验证: README 抓取成功 HTTP 200，含原理、特性表、构建流程、比较表与许可说明。
- 验证状态: ok（README 抓取成功，HTTP 200）
