# python3webspider/proxypool

- 来源: https://github.com/python3webspider/proxypool
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:17+08:00
- 能力: 简易高效代理池。定时抓取免费代理网站、Redis 存储并排序、定时测试剔除不可用、提供随机可用代理 API（/random、/all、/count，支持 count/area/key 参数、GeoLite2 国家筛选、API-KEY 鉴权）。Getter/Tester/Server 三处理器架构，可扩展 crawler。
- 用法: Docker `docker-compose up`；或 Python≥3.6 + Redis，`pip3 install -r requirements.txt` 后 `python3 run.py`（可 `--processor getter|tester|server`）；访问 `http://localhost:5555/random`。
- 限制: 基于公开代理源，可用性低，不适合直接生产爬取；Server 默认监听 0.0.0.0 且 API_KEY 默认空，公网暴露须设 API_KEY。
- 验证: HTTP 200，README 含 docker-compose 运行日志与 requests 对接示例。