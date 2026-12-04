# secrary/andromeda

- 来源: https://github.com/secrary/andromeda
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:51+08:00
- 能力: 用 C/C++ 写的 Android 应用初始逆向工具，宣称比其他方案有性能优势，让安卓 App 的初步逆向更快更简单（早期开发阶段）。
- 用法: 依赖 clang、libzip(libz-dev)、openssl(libssl-dev)；`make` → `./bin/andromeda android_app.apk`；运行后进入命令界面。
- 限制: 早期开发阶段、文档 TODO；作者自述安卓经验有限欢迎贡献；仅 Linux 构建示例。
- 验证: HTTP 200，README 含构建依赖、make 用法与命令截图。