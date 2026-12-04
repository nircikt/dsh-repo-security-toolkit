# jhao104/proxy_pool

- 来源: https://github.com/jhao104/proxy_pool
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/jhao104/proxy_pool/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 爬虫代理 IP 池：定时采集网上免费代理并验证入库，定时验证保证可用性，提供 API 与 CLI 两种使用方式。
- 支持扩展代理源，可增加代理池 IP 质量与数量。
- 默认内置多个免费代理源（开心、快代理、云代理、小幻、89、稻壳、谷德、66、Proxifly、FreeVPNNode、Geonode、RoundProxies）。
- 提供 Docker 镜像与 docker-compose 部署。

## 用法
- 安装：`git clone` + `pip install -r requirements.txt`；配置 `setting.py`（HOST/PORT/DB_CONN/代理源黑名单）。
- 启动：`python proxyPool.py schedule`（调度）与 `python proxyPool.py server`（Web API）。
- API：`/get`（随机代理）、`/pop`（取并删）、`/all`、`/count`、`/delete`，默认 5010 端口。
- 爬虫封装：`requests.get("http://127.0.0.1:5010/get/").json()` 取代理。
- 扩展代理源：在 `fetcher/sources/` 下继承 `BaseFetcher` 实现 `fetch()`。

## 限制
- 免费代理质量有限，README 推荐付费代理（Bright Data）。
- 需要 Redis（DB_CONN 指向 redis）。
- 免费代理可用率不稳定，适合对质量要求不高的场景。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
