# teamhg-memex/scrapy-rotating-proxies

- 来源: https://github.com/teamhg-memex/scrapy-rotating-proxies
- 采集方式: raw HEAD README.md 404 → master/main 404 → HEAD README.rst (HTTP 200)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: Scrapy 下载中间件，实现代理轮换、代理存活检测、按代理并发限速。提供 RotatingProxyMiddleware + BanDetectionMiddleware；支持 ROTATING_PROXY_LIST / ROTATING_PROXY_LIST_PATH（路径优先）；随机指数退避重新探测失效代理；ban 检测策略可自定义（策略类或 spider 方法），默认按非 200/空体/异常判死；每个请求可设 meta['proxy']=None 跳过代理、或指定代理。
- 用法: `pip install scrapy-rotating-proxies`；settings.py 设 ROTATING_PROXY_LIST 或列表路径；DOWNLOADER_MIDDLEWARES 加 'rotating_proxies.middlewares.RotatingProxyMiddleware': 610 与 'rotating_proxies.middlewares.BanDetectionMiddleware': 620。
- 限制: MIT；不自带代理源与 ban 规则，需自行维护代理与站点规则；并发设置默认按代理拆分；面向 Python Scrapy 爬虫场景。
- 验证: raw HEAD README.md/master/main 均 404，README.rst HTTP 200，内容含安装/用法/设置/FAQ。