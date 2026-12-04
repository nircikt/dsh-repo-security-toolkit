# ovobrowsersupport/ovobrowser

- 来源: https://github.com/ovobrowsersupport/ovobrowser
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/ovobrowsersupport/ovobrowser/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:51+08:00
- 能力: 源码级修改的 Chromium 指纹内核（便携浏览器，Windows x64，内核 138/144/150/155）。指纹在 C++ 改后编译进二进制（非 JS 注入/CDP），检测站看到普通 Chrome。5 类独立噪声（Canvas/WebGL/Audio/ClientRects/Font，可关可固定种子）、UA-CH/平台/核数/内存/屏幕/DPR/电池/DNT/语音、WebGL vendor/renderer、隐藏 WebGPU/蓝牙、WebRTC 不漏内网 IP、时区/lang/accept-lang 与出口 IP 对齐；通过大量命令行开关伪装；任意语言拼 argv 拉起 chrome.exe。通过 FingerprintJS/BrowserScan/creepjs 等检测。
- 用法: 解压 zip 取 chrome.exe；`chrome.exe --user-data-dir=... --fingerprint-platform=windows --fingerprint-brand=Chrome --fingerprint-brand-version=150.0.7871.124 --fingerprint-screen=1536x864 --fingerprint-device-scale-factor=1.25 --timezone=... --lang=... --accept-lang=...`；可与 Playwright `launch_persistent_context(executable_path=...)` 集成；代理走本地无认证 SOCKS5 桥（Chromium 不支持账密代理）、SOCKS 时须 --disable-quic。
- 限制: 仅 Windows x64 便携包；指纹浏览器用于多账号/反检测，违反目标站 ToS，仅供研究；文档/示例 MIT，内核随上游许可。
- 验证: 文档/源码分析（仅采集 README，未下载内核）。