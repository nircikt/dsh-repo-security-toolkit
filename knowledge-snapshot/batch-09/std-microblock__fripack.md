# std-microblock/fripack

- 来源: https://github.com/std-microblock/fripack
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:17:04+08:00
- 能力: 把 Frida 脚本打包成可执行交付物（Xposed 模块、注入版 APK、LD_PRELOAD 共享库 .so/.dll、Magisk Zygisk 模块）。Rust 实现，二进制 <10MB（Linux 除外）；一条命令多平台构建；watch 模式热重载 JS；支持 xz LZMA 压缩、配置继承、签名。
- 用法: 从 releases 下载或 `cargo install --git ...`；写 fripack.json（JSON5，每个 key 一个构建目标，type 选 xposed/shared/inject-apk/zygisk）；`fripack build [target]` / `fripack watch <target>`；xposed/inject-apk 需 apktool，watch 需 adb；Android 日志 `adb logcat FriPackInject:D *:S`。
- 限制: Frida ≥17.5.1；Frida 17 起 bridges 不再内置，需 frida-compile 引入；xposed/inject-apk 仅 Android；Linux 产物较大。
- 验证: README 安装/配置/目标类型/watch/日志齐全，raw HEAD 200。