# 知识卡片：zhkl0228/unidbg

- 来源：https://raw.githubusercontent.com/zhkl0228/unidbg/master/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:30:00+08:00

## 能力
Android native 库模拟执行框架（实验性 iOS 模拟），用于学习 ELF/MachO 与 ARM 汇编。支持 JNI Invocation API、JavaVM/JNIEnv、syscall 指令、ARM32/ARM64、inline hook（Dobby）、Android import hook（xHook）、iOS fishhook/substrate/whale、unicorn 后端、dynarmic 快速后端、Apple M1 hypervisor、Linux KVM、内存泄漏检测。

## 用法要点
- MCP 调试：调试器激活时输入 `mcp` 启动 MCP server，供 Cursor 等 AI 工具连接（默认 9239 端口，SSE 端点 `/sse`）。
- 两种模式：断点调试（`Breaker.debug()` 暂停后启动 MCP）、自定义工具（`McpToolkit` 注册可重复调用的工具）。
- 可用工具覆盖寄存器/反汇编/内存/断点/追踪/函数调用，iOS 额外支持 ObjC 类转储与 GPB protobuf schema 导出。
- Worker 池：线程安全对象池复用模拟器实例，支持懒初始化、最大上限、空闲清理、最小空闲。
- 内存泄漏检测：`try (MemoryTracker tracker = emulator.traceMemoryLeaks())` 自动输出 guest backtrace 与 host stack trace。

## 限制
- 仅供教育用途，使用风险自负。
- 许可证：使用 Apache Software Foundation 软件库（README 未单列主许可证）。

## 验证
- README 原文已落盘（本文件）。
- 未在本机编译运行（shell 不可用）。