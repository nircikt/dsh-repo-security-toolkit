# duty1g/x64dbg-mcp-server

## 元数据
- **仓库**: duty1g/x64dbg-mcp-server
- **区间**: batch-03 第 103 个（84–125）
- **来源**: https://raw.githubusercontent.com/duty1g/x64dbg-mcp-server/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: MIT

## 能力
- x64dbg-MCP Server：x64dbg 的原生 MCP（Model Context Protocol）插件，通过 HTTP 暴露调试器完整功能；用 Zig 编写，零依赖、单二进制、x32/x64 一次交叉编译，无需 .NET/Python/运行时。
- **80 个 MCP 工具**：反汇编（Disassemble/DisassembleFunction）、单步（StepInto/StepOver/StepOut）、断点（SetBreakpoint/SetHardwareBreakpoint/SetConditionalBreakpoint/SetMemoryBreakpoint/SetExceptionBreakpoint 等）、内存（ReadMemory/WriteMemToAddress/AllocateMemory/FreeMemory/DumpMemory/DumpModule/GetMemoryMap）、寄存器（GetAllRegisters/SetRegister）、模块（ListModules/GetImports/GetExports）、线程（GetThreads/SwitchThread/SuspendThread/ResumeThread）、调用栈（GetCallStack）、模式扫描（FindPattern）、字符串（SearchForStrings/GetStrings）、交叉引用（GetReferences）、符号（SearchSymbols/ListSymbols）、书签、PE 分析（AnalyzeModule/DetectOEP）、PEB/SEH（GetPEB/GetSEHChain）、跟踪（TraceInto/TraceOver）、加载/附加（LoadBinary/AttachProcess）、调试控制（run/PauseDebug/StopDebug/RestartDebug/WaitForPause/WaitForEvent）、表达式求值（EvalExpression/WatchExpressions）、补丁管理（GetPatches/RestorePatches）、数据库保存（SaveDatabase）等。
- **22 个事件回调**：初始化、停止、断点、异常、单步、附加/分离、DLL 加载/卸载、线程等。
- **传输**：MCP 2024-11-05 规范，Streamable HTTP + SSE，JSON-RPC 2.0；Bearer Token 强制鉴权（首次运行自动生成，每请求校验，防未授权访问）；配置对话框改 IP/端口/token 并自动重启。
- **部署**：把 `dist/` 内容复制到 x64dbg 根目录（x32/x64 均部署），启动 x64dbg 即自动启动 MCP 服务；默认端口 x64 9094、x32 9095。
- **构建**：Zig 0.16-dev+，`zig build -Doptimize=ReleaseSafe --prefix dist`，产物为 x32/plugins/x64dbg-MCP-Server.dp32 与 x64/plugins/x64dbg-MCP-Server.dp64，可从 Linux/macOS/WSL 交叉编译。

## 用法
```json
{
  "mcpServers": {
    "x64dbg": {
      "type": "http",
      "url": "http://localhost:9094/",
      "headers": { "Authorization": "Bearer YOUR_TOKEN_HERE" }
    }
  }
}
```
SSE 旧客户端用 `"type": "sse"`、`http://localhost:9094/sse`。
```console
zig build -Doptimize=ReleaseSafe --prefix dist
```
示例会话：加载 calc.exe → 入口点断点 → 查寄存器 → 读内存 → 单步 3 条并看调用栈。

## 限制
- 面向授权逆向、恶意软件分析、安全研究与教育用途；提供完整调试控制（内存读写、代码执行、进程操作）的网络接口，需自行确保授权。
- 未加密 HTTP 传输，请勿暴露到不可信网络（虽有 Bearer Token，但无 TLS）。
- 绑定地址默认 0.0.0.0，远程访问需改配置；WSL/远程用主机 IP。
- 需要 x64dbg 环境与 Zig 构建链；插件依赖 x64dbg SDK（运行时解析 x64bridge.dll/x64dbg.dll）。
- MCP 协议演进，客户端兼容性需匹配规范版本。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未构建插件或连接实测。
