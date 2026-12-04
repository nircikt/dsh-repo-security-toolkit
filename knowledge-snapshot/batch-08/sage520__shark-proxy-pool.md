# sage520/shark-proxy-pool

- 来源: https://github.com/Sage520/Shark-Proxy-Pool
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:50+08:00
- 能力: 免费代理池（三组件）：Platform(Java，调度+开放接口)、Check(Golang，校验有效性/可用性/HTTPS/POST)、Spider(Python，抓取免费代理，支持 cron)。提供 HTTP API（按 port/type/anonymous/supportHttps/supportPost/country/province/respType 过滤，json/txt），Web 页面国际化、存活率、点击复制。
- 用法: Docker：`git clone` → `cd compose && docker-compose up -d` → `http://localhost:80`；接口 `GET https://proxy.010438.xyz/api/get?type=1&country=中国`；新增爬虫改 `Shark-Proxy-Spider/fetcher/fetcher.py` 与 `config.py`。
- 限制: 免费代理收集自互联网，不对有效性负责，用户自担法律责任；接口限并发 1 秒 5 次，超限进黑名单。
- 验证: HTTP 200，README 含架构、接口文档与爬虫扩展说明。