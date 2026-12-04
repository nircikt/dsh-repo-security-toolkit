# spiderclub/haipproxy

- 来源: https://github.com/spiderclub/haipproxy
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:17:04+08:00
- 能力: 高可用低延迟高匿 IP 代理池。Python + Redis + scrapy-splash 架构；代理采集器/校验器/调度器分布式部署；按站点（如 zhihu）分队列校验；提供 Python 客户端与 squid 二级代理两种取 IP 方式；Sentry/Prometheus+Grafana 监控。
- 用法: 安装 Python3+Redis，改 config/settings.py 的 REDIS_HOST 等；`pip install -r requirements.txt`；`python crawler_booter.py --usage crawler|validator`、`python scheduler_booter.py ...`；客户端 `ProxyFetcher('zhihu', ...).get_proxy()`；或 docker-compose 一键（含 squid，代理 http://squid_host:3128）。
- 限制: 高度依赖 Redis；GFW 下部分站点需科学上网或关闭 GFW 任务队列；代码从 release 下载，master 不保证稳定；同 IP 对不同站点效果差异大，需定制校验器。
- 验证: README 快速开始/客户端/监控齐全，raw HEAD 200。