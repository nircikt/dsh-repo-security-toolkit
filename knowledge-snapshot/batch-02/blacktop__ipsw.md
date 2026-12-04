# blacktop/ipsw

- 来源 URL: https://github.com/blacktop/ipsw
- 采集方式: web_fetch https://raw.githubusercontent.com/blacktop/ipsw/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: Apple 固件研究与逆向的命令行瑞士军刀；下载/解包 IPSW/OTA/macOS 安装器/Xcode/KDK、Mach-O 检查（load commands/符号/签名/entitlements/ARM64 反汇编）、dyld 共享缓存（符号/交叉引用/提取 dylib/dump ObjC 头/Swift 元数据）、内核（KEXT/syscall/符号/比较）、IMG4/AEA 解密、iBoot/协处理器固件、设备（AFC/日志/开发者镜像）、App Store Connect、崩溃符号化、Frida、LLM 反编译（--dec）；内置 agent skill。
- 用法要点: macOS `brew install blacktop/tap/ipsw` 或 `brew install ipsw`；Linux `snap install ipsw`；Windows scoop；`ipsw skill install [--agent claude]`；`ipsw download ipsw --device iPhone16,1 --latest`、`ipsw extract --kernel`、`ipsw dyld extract`、`ipsw class-dump ... --headers`、`ipsw macho disass --arch arm64e --symbol _main`、`ipsw idev list`；配置 `~/.config/ipsw/config.yaml`；`ipswd` 守护进程 REST API。
- 限制: 需 Go1.26+/CGO 构建；部分命令依赖宿主 OS/构建变体（如 Frida 单独构建）；需自备固件。
- 验证状态: ok（README 抓取成功，HTTP 200）