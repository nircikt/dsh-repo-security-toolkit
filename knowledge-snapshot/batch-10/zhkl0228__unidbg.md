# 知识卡片：zhkl0228/unidbg

- 来源：https://raw.githubusercontent.com/zhkl0228/unidbg/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:58:00+08:00

## 能力
unidbg：基于 unicorn 的 Android native 库模拟执行框架（实验性 iOS 模拟），用 Java 黑盒调用 so/可执行文件，面向 ELF/MachO 格式与 ARM 汇编学习。特性：JNI Invocation API（可调 JNI_OnLoad）、JavaVM/JNIEnv、syscall 模拟、ARM32/ARM64、Inline hook（Dobby）、Android import hook（xHook）、iOS fishhook/substrate/whale、unicorn 后端（console debugger/gdb stub/instruction trace/内存读写 trace）、iOS objc/swift runtime、dynarmic 快速后端、Apple M1 hypervisor、Linux KVM、内存泄漏检测；新增 MCP（Model Context Protocol）调试器，可让 Cursor 等 AI 工具连接。

## 用法要点
- 典型流程：`AndroidEmulatorBuilder.for64Bit().build()` → `vm.loadLibrary(...)` → `callJNI_OnLoad` → `resolveClass` → 调用目标方法。
- MCP：调试器 `attach()` 加断点，控制台输入 `mcp`（或 `mcp 9239`）启动 MCP server；Cursor 配置 `{"mcpServers":{"unidbg-mcp-server":{"url":"http://localhost:9239/sse"}}}`。或用 `McpToolkit` 注册自定义工具重复调用目标函数。
- 内存泄漏：`try (MemoryTracker tracker = emulator.traceMemoryLeaks()) { ... }`。
- Worker 池：`WorkerPoolFactory.create(MyWorker::new)` 复用模拟器实例。
- 示例在 `src/test`（TTEncrypt、JniDispatch32/64、Utilities32/64 等）。

## 限制
- README 声明为教育项目，使用风险自负（Use it at your own risk）。
- 使用 Apache 软件基金会等第三方库（见 README Thanks）。
- 面向本人授权的 so/算法分析。
- 未在本机运行（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机运行（shell 不可用）。