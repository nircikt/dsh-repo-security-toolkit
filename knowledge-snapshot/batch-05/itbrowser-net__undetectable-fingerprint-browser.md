# itbrowser-net/undetectable-fingerprint-browser

- 来源: https://github.com/itbrowser-net/undetectable-fingerprint-browser
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/itbrowser-net/undetectable-fingerprint-browser/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 开源、模块化、可编程的反检测浏览器，针对现代网站指纹与检测系统。
- 全面指纹伪造：Canvas、WebGL/WebGL2、AudioContext、ClientRects/DOMRect、字体、时区/语言、硬件并发、设备内存、屏幕分辨率/色深、触摸/移动端指示。
- 一致性分析引擎：保证各伪造字段逻辑一致，消除冲突检测信号。
- 内置防泄漏：WebRTC、自适应 Canvas/WebGL、自动化模块（Puppeteer/Playwright 兼容）、代理注入（SOCKS5/HTTP/TLS）、GPS/传感器、本地 JS 注入（CSP 绕过）。
- 自动化就绪：框架兼容（Puppeteer/Playwright/DevTools/WebSocket）、JS API 与 CLI。

## 用法
- 下载预编译包：release 的 `fingerprint_browser_v1.0.7z`。
- CLI 生成指纹：`./itbrowser_fingerprint.exe`；启动：`chrome --itbrowser=myfingerprint.json`。
- 自动化：`chrome.exe --user-data-dir=... --itbrowser=... --proxy-server=... --remote-debugging-port=9222`。
- 源码构建需与 Chromium 源码合并。

## 限制
- README 声明仅限合法/伦理用途（安全研究、自动化测试、开发环境模拟）。
- 需要 Chromium 源码合并构建，预编译包为主要使用方式。
- 许可证未在 README 明确标注。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
