# thelok1s/florida-zygisk

- 来源: https://github.com/thelok1s/florida-zygisk
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:17:04+08:00
- 能力: Magisk/KSU/APatch 模块，开机自动启动 Florida（反检测 frida-server，基于 Ylarod/Florida 对 frida 源码打补丁构建）。基于 ViRb3/magisk-frida 模板；GitHub Actions 每周检查 frida 新版本并从源码构建发布模块 ZIP；支持 arm/arm64/x86/x86_64；运行时在模块描述显示端口/PID，KSU Action 按钮可切换启停。
- 用法: 从 Releases 下 `florida-zygisk-*.zip`，Magisk/KSU/APatch 刷入重启；`adb forward tcp:$PORT tcp:$PORT` 后 `frida -H 127.0.0.1:$PORT <target>`；日志 `/data/local/tmp/florida-zygisk.log`；本地构建需 NDK r29+ 打 patches 后 build.py 打包。
- 限制: 需 Magisk≥24/KernelSU/APatch；仅指定架构；Florida 上游 CI 不稳故自行构建；见 LICENSE。
- 验证: README 关于/更新/要求/安装/连接/构建齐全，raw HEAD 200。