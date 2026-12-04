# geekbyter/ipproxy

- 来源: https://github.com/geekbyter/ipproxy
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/geekbyter/ipproxy/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:20+08:00
- 能力: 基于 Python aiohttp/re/bs4/tesseract 的代理 IP 池，数据持久化到 Redis。抓取国外免费代理站，附带主流 UA 池；三种抓取模式（协程式 / 线程池 / 线程池+异步），两种可用性测试方法；Flask Web 展示。
- 用法:
  - 环境: Python 3.7、aiohttp、aioredis、gevent、lxml、bs4、flask、pytesseract；`pip install -r requirements.txt`
  - 需自行安装配置 Redis 与 tesseract 引擎
  - 终端: 运行 `proxy.py`（config.py/headers.py 同目录）；Web: 启动 `main.py`（从 Redis 取数）
  - 配置: config.py（UA/代理站/测试 IP）、headers.py（随机 UA）、proxy.py（解析逻辑）
- 限制: 仅供个人学习交流、勿非法用途；国内代理站多已废弃改用国外站（需科学上网获取）；国外代理响应慢易 Connection reset；项目大概率不再更新，免费代理可用率低、多为透明代理易检测。
- 验证: README 含说明、更新进度、开发环境、运行方式、结果截图、自定制说明，内容完整。
- 验证状态: 文档/源码分析