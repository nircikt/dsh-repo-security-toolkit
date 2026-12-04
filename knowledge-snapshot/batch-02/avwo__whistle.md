# avwo/whistle

- 来源 URL: https://github.com/avwo/whistle
- 采集方式: web_fetch https://raw.githubusercontent.com/avwo/whistle/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 基于 Node.js 的跨平台网络抓包与调试工具；HTTP/HTTPS/HTTP2/WebSocket/TCP 抓包与改包；HTTP/HTTPS/Socks/反向代理；内置 Weinre/Console/Composer；规则配置改请求响应；插件扩展；可作为 NPM 模块；跨平台（macOS/Windows/Linux，含无界面服务器）。
- 用法要点: `npm i -g whistle` 或 `brew install whistle`；`w2 start` 启动、`w2 ca` 装根证书、`w2 proxy [host:port]` 设代理、`w2 status/restart/stop`；桌面用户推荐 whistle-client；官方文档 wproxy.org。
- 限制: HTTPS 抓包需装根证书；需 Node.js>=16；无界面服务器需命令行部署。
- 验证状态: ok（README 抓取成功，HTTP 200）