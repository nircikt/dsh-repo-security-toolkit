# nopechallc/nopecha-python

- 来源: https://github.com/NopeCHALLC/nopecha-python
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/nopechallc/nopecha-python/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:49+08:00
- 能力: NopeCHA 验证码服务的 Python API 绑定（v2 支持同步/异步与多 HTTP 库：requests/aiohttp/httpx/urllib）。提供 solve_recaptcha/recognize_recaptcha/status 等；并含扩展构建器 build_chromium（下载/更新扩展并注入 API Key 设置，可直接配合 undetected_chromedriver 加载）。
- 用法: `python3 -m pip install nopecha`；`RequestsAPIClient("API_KEY").solve_recaptcha(sitekey,url)`；异步 `AsyncHTTPXAPIClient`；`build_chromium({"key":...})` 返回扩展路径配合 `load-extension=`。
- 限制: 需 NopeCHA API Key（付费额度）；绕过验证码仅供研究；v1→v2 需迁移到 client 类。
- 验证: 文档/源码分析（仅采集 README，未安装）。