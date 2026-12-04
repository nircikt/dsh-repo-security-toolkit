# ahmedmani/pairipfix

- 来源 URL: https://github.com/ahmedmani/pairipfix
- 采集方式: web_fetch https://raw.githubusercontent.com/ahmedmani/pairipfix/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: LSPosed 模块，绕过以 APK 安装（非 Google Play）时的 "Get this app from Play" 屏幕。针对 Google pairipcore（libpairpcore.so）的 Play 安装校验；pairip 还会做签名校验与 Frida/GDB 检测，本模块只绕过 Play 安装校验这一项。
- 用法要点: 安装 LSPosed 环境后启用该模块，对目标应用勾选作用域并重启应用；若应用秒退，改用 BetterKnownInstalled（https://github.com/Pixel-Props/BetterKnownInstalled）。
- 限制: 仅绕过 Play 安装校验，不处理签名校验与反调试；部分设备会被检测；可能 instant crash 需替代方案。
- 验证状态: ok（README 完整抓取）