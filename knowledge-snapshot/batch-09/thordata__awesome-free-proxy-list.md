# thordata/awesome-free-proxy-list

- 来源: https://github.com/thordata/awesome-free-proxy-list
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:17:04+08:00
- 能力: 每日+每6h自动验证的免费代理清单（GitHub Actions，零服务器成本）。每个代理带元数据：GeoIP 国家、延迟档、匿名度（elite/anon/transparent）、存活 streak、ASN 推断 IP 类型（datacenter/residential）；输出 txt/json/csv/按国家/最快速/top-trusted/Clash/V2Ray/Surge 订阅 + 在线仪表盘；本地可跑 scripts/update.py（scrape→validate→enrich→export）。
- 用法: `curl .../proxies/all.txt`；Python requests / Node axios 走代理；一键导入 Clash Verge/V2RayN/Surge 订阅链接；本地 `pip install -r requirements.txt && python scripts/update.py`（--refresh 轻量刷新）。
- 限制: MIT；免费代理不稳定且多为 datacenter IP，transparent 会泄漏真实 IP，禁止用于登录/支付/敏感数据；仅聚合公共源，不运营代理。
- 验证: README 能力表/下载/本地运行/IP 类型/FAQ 齐全，raw HEAD 200。