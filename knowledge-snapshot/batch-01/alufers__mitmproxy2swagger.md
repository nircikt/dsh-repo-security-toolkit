# alufers/mitmproxy2swagger

- 来源 URL: https://github.com/alufers/mitmproxy2swagger
- 采集方式: web_fetch https://raw.githubusercontent.com/alufers/mitmproxy2swagger/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 将 mitmproxy 抓包自动转换为 OpenAPI 3.0 规范的工具，用于通过运行 App 抓流量自动逆向 REST API。支持 mitmproxy flow 文件与浏览器 DevTools 导出的 HAR（自动识别）。两遍处理：第一遍生成 x-path-templates（带 ignore: 前缀），手工编辑去掉 ignore: 并调整参数，第二遍生成端点描述；可 --examples 加示例数据、--headers 加头（注意敏感数据）；可基于已有 schema 增量合并多次抓包。
- 用法要点: `pip install mitmproxy2swagger`；`mitmweb` 抓包并 Save 为 flow；`mitmproxy2swagger -i <flow> -o <schema> -p <api_prefix>`（prefix 如 https://api.example.com/v1）；编辑 schema 去 ignore:；再跑一次同命令（可加 --examples/--headers）；HAR 从 DevTools Network→Export HAR 后同流程。Docker 亦可。
- 限制: 需人工确定 api_prefix 与编辑 ignore 列表；--examples/--headers 可能写入 token/密码/个人信息；仅还原 REST 风格 API。
- 验证状态: ok（README 完整抓取）