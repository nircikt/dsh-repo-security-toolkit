# duty1g/x64dbg-mcp-server

- 来源: https://github.com/duty1g/x64dbg-mcp-server
- 采集方式: raw HEAD README（HTTP 200，README.md）
- 时间: 2026-12-04T08:05:00+08:00
- 能力: x64dbg-MCP Server —— 用 Zig 编写的原生 MCP（Model Context Protocol）插件，将 x64dbg 完整调试能力经 HTTP 暴露给 AI 助手；80 个 MCP 工具（断点、单步、内存读写、寄存器、模块、线程、调用栈、模式扫描、字符串、xref、符号、PE 分析、OEP 检测、模块转储等）与 22 个事件回调；零依赖单二进制，x32/x64 同源码交叉编译，Streamable HTTP + SSE 双传输，Bearer 令牌鉴权。MIT。
- 用法: 将 dist/ 内容复制到 x64dbg 根目录，启动 x64dbg 即自动起服务（x64 端口 9094、x32 端口 9095）；在 MCP 客户端配置 http url 并带 `Authorization: Bearer <token>`；构建 `zig build -Doptimize=ReleaseSafe --prefix dist`。
- 限制: 必须运行于 x64dbg 进程内；每请求强制 Bearer 令牌；HTTP 未加密，勿暴露到不可信网络；具备完整进程读写与执行能力，属红队/逆向工具。
- 验证: raw HEAD README.md 返回 HTTP 200，正文含 “80 MCP Tools”、“Bearer Auth” 与安装/构建说明。
