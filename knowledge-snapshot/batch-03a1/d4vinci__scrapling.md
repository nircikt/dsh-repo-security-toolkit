# d4vinci/scrapling

- 来源 URL: https://github.com/d4vinci/scrapling
- 采集方式: raw HEAD README — `https://raw.githubusercontent.com/d4vinci/scrapling/HEAD/README.md` (HTTP 200)
- 采集时间: 2026-12-04T08:05:00+08:00
- 能力: Python 网页抓取框架，把快速 HTTP 请求、隐身浏览器、强解析与并发爬虫合一。核心：`Fetcher`（HTTP、浏览器 TLS 指纹/UA 伪装、HTTP/3）、`StealthyFetcher`（Playwright Chromium/Chrome 隐身，绕 Cloudflare Turnstile/Interstitial）、`FetcherSession`/`StealthySession`（Cookie 与状态保持）、`ProxyRotator` 代理轮换、域名/广告拦截（约 3500 广告域名）、DNS-over-HTTPS 防泄漏、CDP 远程浏览器（`cdp_url`/`SCRAPLING_EXECUTABLE_PATH`）、后台 API 捕获（`record_requests=True` + `session.network.search()`）。爬虫：Scrapy 式 `Spider` API（`start_urls`/异步 `parse`）、并发与 AutoThrottle、`crawldir` 暂停/恢复、流式输出、robots.txt 合规、模板 `CrawlSpider`/`SitemapSpider`/`XMLFeedSpider`/`CSVFeedSpider`/`ShopifySpider`、`LinkExtractor`、JSON/JSONL/CSV/XML 导出。解析：CSS/XPath/文本/正则选择、相似元素匹配、自适应元素追踪、`page.markdown()` 输出干净 Markdown。AI：MCP server、Agent Skill、RAG-ready Markdown。另有 CLI（`scrapling shell`/`scrapling extract`）、Scrapy 集成、Docker 镜像（pyd4vinci/scrapling）。
- 用法要点: `pip install scrapling`（默认仅解析器）；用 fetchers/spiders 需 `pip install "scrapling[fetchers]"` 后 `scrapling install`；AI 相关装 `[ai]`、RAG 装 `[rag]`、shell 装 `[shell]`、全量装 `[all]`。代码示例：`Fetcher.get(url).css('.quote .text::text').getall()`；隐身 `StealthyFetcher.fetch(url, solve_cloudflare=True)`；爬虫子类化 `Spider` 后 `Spider(crawldir=...).start()`；CLI `scrapling extract get <url> out.md --css-selector ...`；MCP 注册 `scrapling-mcp`。
- 限制: 基础安装不含任何 fetcher/spider 依赖，直接 import 会 `ModuleNotFoundError`；隐身与反检测不保证 100% 绕过，且涉及反爬对抗；作者声明仅供教育/研究，需遵守 robots.txt 与站点服务条款；浏览器资源需 `scrapling install` 下载。
- 验证: README 抓取成功 HTTP 200，含特性、代码示例、基准、安装与可选依赖说明，结构完整自洽。
- 验证状态: ok（README 抓取成功，HTTP 200）
