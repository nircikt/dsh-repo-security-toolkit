# furyteamtop/fury-antidetect-browser

- 来源: https://github.com/furyteamtop/fury-antidetect-browser
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/furyteamtop/fury-antidetect-browser/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:19+08:00
- 能力: 免费开源反检测浏览器，自带 Chromium 158 fork（48 个补丁，C++ 层伪造指纹而非注入 JS），支持真实团队协作。三种运行形态：Solo（本地无服务器）、Team 自托管（一个二进制 + PostgreSQL）、Team 托管。指纹确定性（同 profile 每次 canvas hash 相同），覆盖 platform/UA/WebGL/screen/Client Hints/timezone/webdriver 等；内置 MCP server（fury-agent mcp）供 Claude/Cursor 等 AI 助手控制；扩展 .crx、代理、域名黑白名单、指纹探针 detect-suite。
- 用法:
  - 构建: `git clone ... && cargo build --release`；桌面 `cd desktop && npm install && npm run app:build`；核心构建见 docs/03
  - 运行: `cargo run -p fury-agent -- serve`（可 `FURY_CORE=/path/to/Chromium`）
  - 直接启动 persona: `cargo run -p fury-agent -- launch shared/personas/windows-11-rtx4060-1920x1080.json --proxy socks5://... --timezone Europe/Berlin`
  - 自检: `cd tools/detect-suite && python3 -m http.server 8791`
- 限制: 开发中；macOS 已签名公证、Windows 未签名（SmartScreen）；Linux 非目标；speech synthesis 声音跨 OS 会泄漏；Widevine 不分发；AGPL-3.0（agent/server/desktop 等），core/patches BSD-3，shared Apache-2.0；禁止用于欺诈/撞库/钓鱼。
- 验证: README 极详尽（架构、三种部署、works today、构建/运行、detect-suite、文档索引、未完成项、许可），内容自洽。
- 验证状态: 文档/源码分析