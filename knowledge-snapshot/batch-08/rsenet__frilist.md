# rsenet/frilist

- 来源: https://github.com/rsenet/FriList
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:50+08:00
- 能力: 实用 Frida 移动脚本合集（Android/iOS）。分类：Observer（Crypto/DeepLink/Network: OkHttp/TLS keylogger/NSURL/WebView/Storage: cookies/filesystem/keychain/plist/SQLite 等）、Security Bypass（Biometric、Certificate Pinning、Debug/Emulator、FlagSecure、Location、Root/Jailbreak、WebView、WiFi、anti-frida）、Static Analysis（枚举 dex 类/方法、环境信息）、Specific Software、Other（injector/stetho）。
- 用法: `frida -U -f XXX -l script-name.js`；脚本命名规范含 Description/Usage/Credit/Link；欢迎 PR 增补。
- 限制: GPLv3；多数脚本非作者原创（署名见各文件）；需自备 Frida 环境与目标设备。
- 验证: HTTP 200，README 含完整脚本目录树。