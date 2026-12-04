# oss-invisible/playwright

- 来源: https://github.com/oss-invisible/playwright
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/oss-invisible/playwright/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:50+08:00
- 能力: invisible_playwright——运行在 C++ 源码级补丁的反检测 Firefox 上的 Playwright，指纹在引擎内设定（navigator/屏幕/GPU/WebGL/canvas/字体/音频/WebRTC/时区/网络，无 JS shim），鼠标走贝塞尔真人轨迹、输入 isTrusted 为真；API 与 Playwright 同步/异步完全一致（tracing/HAR/CDP/APIRequestContext 除外会明确报错）。每会话随机指纹、可 seed 复现、pin 指定字段、代理（socks5/4/http/https，DNS 走代理）、timezone 随出口 IP、launch_server 一浏览器多客户端。
- 用法: 装 uv，`uv init --python ">=3.11"`，`uv add invisible-playwright`，`uv run invisible-playwright fetch`（下载 sha256 校验引擎）；`from invisible_playwright import InvisiblePlaywright; with InvisiblePlaywright(proxy=...) as browser: ...`；CLI `invisible-playwright fetch|version`。
- 限制: 仅 Windows/Linux x86_64（arm64 停在 firefox-55）；反检测绕过违反目标站 ToS，仅供研究；MIT（引擎 MPL-2.0）。
- 验证: 文档/源码分析（仅采集 README，未安装）。