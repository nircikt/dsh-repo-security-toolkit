# tiwe0/runidbg

- 来源: https://github.com/tiwe0/runidbg
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: 纯 Rust 高性能 Android ARM64 .so 仿真器 / 二进制 Tracer / 污点分析 / 时间旅行逆向引擎（Rust + unidbg 思路）。四引擎后端（Unicorn 2.1 / Dynarmic JIT / Linux KVM / macOS Hypervisor）；完整 Android 原生运行时（ELF 动态链接、110+ HLE、JNI 1.6、APK 内存直载、DeviceProfile）；零拷贝 Tracer、单文件 .rtrace、strings/funcs/decompile v2、前向/反向污点切片、内置 good64 汇编器与 Inline Hook、OLLVM/VM 助手、.rtape 时间旅行 + GDB 反向、QuickJS 脚本 + 多核 RPC、41 工具 MCP、runidbg-zygisk 真机进程内 1:1 零拷贝混合 Trace（Magisk/KSU/APatch，1.3MB）。
- 用法: 下 Releases 预编译或 `cargo build --release --bin runidbg-cli`；`runidbg-cli run|serve|asm|dump|regs|strings|funcs|taint|decompile|vm|batch-diff|triage|pack|mem|ui|mcp`；QuickJS 脚本 `Emu.create/load/jniOnLoad/rpc.exports`；zygisk 刷入 + config.json + zygisk-trace.sh。
- 限制: MIT；专注 Android ARM64（ARM32/iOS 用 unidbg）；仅研究/授权测试；部分高级特性需真机/Root。
- 验证: raw HEAD 200，含 highlights/quick start/zygisk/benchmarks/docs。