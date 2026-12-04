# qbdi/qbdi

- 来源: https://github.com/QBDI/QBDI
- 采集方式: raw HEAD README 404 → api.github.com readme (HTTP 200, README.rst, base64)
- 时间: 2026-12-04T07:17+08:00
- 能力: QuarkslaB Dynamic Binary Instrumentation —— 模块化、跨平台、跨架构的 DBI 框架。支持 Linux/macOS/Android/iOS/Windows，x86/x86-64/ARM/AArch64；C/C++ API 及 Python(PyQBDI)/JS(Firda) 绑定；提供指令/基本块/内存访问/异常/系统调用/IO 多级插桩；含 LD_PRELOAD 与 macOS 注入器 QBDIPreload；与 Frida 集成。限制：不处理信号、多线程、C++ 异常机制。
- 用法: 安装 `pip install PyQBDI` 或从 GitHub Releases 取 C/C++ 包；源码构建需 cmake≥3.12、ninja/make、C++17，按 `cmake/config/config-OS-ARCH.sh` 配置后 `ninja`。
- 限制: 不处理信号/多线程/C++ 异常；iOS 支持不稳定需越狱设备；32 位 Python 仅 x86。
- 验证: HEAD README 404，API 返回 README.rst（200，base64 解码为 rST 文档）。