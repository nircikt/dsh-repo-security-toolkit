# proxyshard/shardbrowser

- 来源: https://github.com/proxyshard/shardbrowser
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:17+08:00
- 能力: 开源反检测浏览器启动器（ShardBrowser Launcher），基于打过补丁的 Chromium 158，引擎级指纹伪造（Blink/V8/网络栈、WebGL/WebGPU/Canvas/字体/TLS ClientHello/WebRTC/QUIC）；四种控制面（桌面 UI / 本地 HTTP API 127.0.0.1:40325 / MCP server / Python-Node-Rust SDK）；220+ 设备档案；自动化项目、同步窗口、指纹编辑器、Cookie 导入导出。
- 用法: 下载 Release（.dmg/.msi/.AppImage/.deb）或 `npm install && npm run tauri dev` 源码构建；API 用 Bearer JWT，`POST /profiles/{id}/start?cdp=true` 取 CDP 端点；SDK `pip install shardx` / `npm install @proxyshard/shardx` / `cargo add shardx`。
- 限制: 启动器源码 MIT；浏览器引擎为闭源二进制，禁止逆向/再分发/商用反检测产品；完整 QUIC/WebRTC 需支持 SOCKS5 UDP relay 的代理；Windows 构建未签名。
- 验证: HTTP 200，README 含 fingerprint.com/pixelscan/browserscan 等验证截图与对比表。