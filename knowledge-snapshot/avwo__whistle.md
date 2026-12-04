# 知识卡片：avwo/whistle

- 来源：https://api.github.com/repos/avwo/whistle/readme（base64 解码）
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T08:10:00+08:00

## 能力
基于 Node.js 的跨平台 Web 调试代理，支持 HTTP/HTTPS/HTTP2/WebSocket/TCP 的抓包、改包、Mock、转发。界面：Weinre（远程调试）、Console、Composer。可跨平台（macOS/Windows/Linux），支持插件扩展。

## 用法要点
- 安装：`npm i -g whistle`；Homebrew `brew install whistle`。
- 启动：`w2 start`；停止 `w2 stop`；重启 `w2 restart`；状态 `w2 status`。
- 代理：`w2 proxy [host:port]`，如 `w2 proxy 10.x.x.x:8899`。
- 插件：Node.js 编写，遵循 W2 插件规范。
- 客户端：https://github.com/avwo/whistle-client。
- 文档：https://wproxy.org/docs/getting-started.html。

## 限制
- 许可证 MIT。
- 无 GUI 客户端（Linux），依赖浏览器访问。
- 部分高级功能需插件。

## 验证
- README 原文已落盘（本文件）。
- 未在本机安装（shell 不可用）。