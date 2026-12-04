# oxooo/proxypoolwithui

- 来源: https://github.com/OxOOo/ProxyPoolWithUI
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/oxooo/proxypoolwithui/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:51+08:00
- 能力: 简易免费代理池（Python3.6+，跨平台）。定时爬取网上免费代理、定时验证可用性、集成 API 返回可用代理、无需第三方数据库一键启动、自带 Web 管理界面查看/启停代理与配置；集成多个免费代理源（快代理/66/云代理/ProxyScan/ProxyScrape 等），爬取器在 fetchers/ 可扩展。
- 用法: `git clone`；`pip3 install -r requirements.txt`；`python3 main.py`；浏览器 `http://localhost:5000` 管理界面；API `/fetch_random` 随机取一个、`/fetch_all` 取全部；Docker `docker build --tag proxy_pool .` 后 `-p 5000:5000` 运行；配置在 config.py。
- 限制: 免费代理质量/稳定性差；仅适配 Python3；仅供测试用途。
- 验证: 文档/源码分析（仅采集 README，未运行）。