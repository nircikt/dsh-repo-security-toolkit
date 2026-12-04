# fog-forest/free-proxy-pool

- 来源: https://github.com/fog-forest/free-proxy-pool
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/fog-forest/free-proxy-pool/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:17+08:00
- 能力: 轻量免费代理 IP 池工具（MIT）。多线程爬取 10+ 免费代理源（云代理、快代理、开心代理、积流代理、911Proxy、LumiProxy、ProxyScrape、OpenProxyList 等），自动多线程验证、定时循环更新，输出标准 JSON（normal_proxies / anonymous_proxies / update_time）。
- 用法:
  - `pip install -r requirements.txt`
  - `python main.py`，按向导配置循环间隔（默认 2h）与代理类型（all/normal/anonymous）
  - 结果写入 `proxy_ip.json`
  - 扩展代理源: 在 `config/proxy_sources.py` 添加配置，必要时在 `utils/crawler.py` 增加解析方法
- 限制: 仅供学习测试，需遵守目标站 robots.txt；免费代理稳定性/安全性差，勿用于敏感场景；部分源有频率限制，可调 `delay`；页面结构变更会导致解析失败。
- 验证: README 含特性表、代理源状态表、快速使用、输出 JSON 样例、扩展指南，内容完整。
- 验证状态: 文档/源码分析