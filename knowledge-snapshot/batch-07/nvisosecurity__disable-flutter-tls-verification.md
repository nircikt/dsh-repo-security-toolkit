# nvisosecurity/disable-flutter-tls-verification

- 来源: https://github.com/NVISOsecurity/disable-flutter-tls-verification
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/nvisosecurity/disable-flutter-tls-verification/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:49+08:00
- 能力: 一个 Frida 脚本，通过模式匹配定位 boringssl `ssl_verify_peer_cert`（handshake.cc）来禁用 Flutter 应用的 TLS 证书校验，用于抓包/中间人。支持 Android x86/x64 与 iOS x64。
- 用法: `frida -U -f your.package.name -l disable-flutter-tls.js --no-pause`；或 codeshare `frida -U --codeshare TheDauntless/disable-flutter-tls-v1 -f YOUR_BINARY`；若无效需用 Proxydroid/Android -http-proxy、iOS OpenVPN/rogue AP，并把 libflutter.so/Flutter 放入 libflutter_samples 用 verify.py 校验。
- 限制: 仅针对 Flutter 的 TLS 校验（额外 SSL pinning 插件需配合 objection 等自行 RE）；Flutter 默认不走系统代理；仅供授权测试。
- 验证: 文档/源码分析（仅采集 README，未运行）。