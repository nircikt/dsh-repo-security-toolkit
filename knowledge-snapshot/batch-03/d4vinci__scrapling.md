# d4vinci/scrapling

## 元数据
- **仓库**: d4vinci/scrapling
- **区间**: batch-03 第 84 个（84–125）
- **来源**: https://raw.githubusercontent.com/d4vinci/scrapling/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: BSD-3-Clause

## 能力
- Python Web 抓取框架：快速 HTTP 请求 + 隐身浏览器（StealthyFetcher/StealthySession，基于 Playwright Chromium/Chrome）+ 强力解析 + 并发爬取，一体。
- 抓静态页、渲染 JS、与网站交互、抓取 API 调用。
- 反爬：Cloudflare Turnstile/Interstitial 处理、TLS/浏览器指纹伪装、HTTP/3、DoH 防 DNS 泄漏、CDP 远程浏览器。
- 解析：CSS/XPath/文本/正则/BeautifulSoup 风格选择、智能元素跟踪（页面变化后重定位）、相似元素查找、自动生成选择器、`page.markdown()` 输出 LLM 可用的干净 Markdown（RAG 就绪）。
- Spider 框架：Scrapy 风格 API、并发爬取、多会话（HTTP + 隐身浏览器混合）、`crawldir` 暂停/恢复、流式输出、AutoThrottle 自适应限速、robots.txt 合规、开发模式缓存回放、模板爬虫（CrawlSpider/SitemapSpider/ShopifySpider 等）、LinkExtractor、JSON/JSONL/CSV/XML 导出。
- AI 集成：MCP Server（Claude/Cursor 等可驱动浏览器抓取、截图、后台 API 捕获，含反 Prompt-Injection 处理）、Agent Skill。
- CLI 与交互式 Shell：`scrapling shell`、`scrapling extract get/fetch ...` 免代码抓取。
- 性能：解析基准快于 Parsel/Scrapy、PyQuery、Selectolax、BS4；内存高效；92% 测试覆盖；Docker 镜像自动构建。
- 可 drop-in 集成 Scrapy：`@scrapling_response` 装饰器。

## 用法
```bash
pip install scrapling
pip install "scrapling[fetchers]" && scrapling install   # 浏览器支持
pip install "scrapling[all]"                            # 全部功能
scrapling shell
scrapling extract get 'https://quotes.toscrape.com/' quotes.md --css-selector '.quote' --impersonate 'chrome'
```
```python
from scrapling.fetchers import Fetcher
page = Fetcher.get('https://quotes.toscrape.com/')
quotes = page.css('.quote .text::text').getall()
```
```python
from scrapling.fetchers import StealthyFetcher
page = StealthyFetcher.fetch('https://nopecha.com/demo/cloudflare', solve_cloudflare=True)
data = page.css('#padded_content a').getall()
```
```python
from scrapling.spiders import Spider
class QuotesSpider(Spider):
    name = "quotes"
    start_urls = ["https://quotes.toscrape.com/"]
    async def parse(self, response):
        for quote in response.css('.quote'):
            yield {"text": quote.css('.text::text').get()}
result = QuotesSpider().start()
result.items.to_json("quotes.json")
```

## 限制
- 仅支持 Python 3.10+。
- 基础 `pip install scrapling` 只含解析引擎，不含 fetchers/spiders，需 `[fetchers]` 等 extras。
- 隐身浏览器功能需要下载浏览器及系统依赖（`scrapling install`）；HTTP 请求无需浏览器。
- MCP/AI 功能需 `[ai]` extra；RAG 需 `[rag]`；shell 需 `[shell]`。
- 免责声明：仅供教育与研究用途。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未在本机安装或运行。
