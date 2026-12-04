# mrexodia/ida-pro-mcp

- 来源: https://github.com/mrexodia/ida-pro-mcp
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/mrexodia/ida-pro-mcp/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:17+08:00
- 能力: 通过 MCP（Model Context Protocol）在 IDA Pro 中做「vibe reversing」的服务器，向 LLM 客户端暴露反编译、反汇编、交叉引用、类型/结构、内存读写、补丁、调试器控制、py_eval 等工具；支持 idalib 无头模式与 GUI 模式，多数据库 worker 会话模型。
- 用法: 需 Python 3.11+、IDA Pro 8.3+（推荐 9，IDA Free 不支持）、uv；`uv run ida-pro-mcp --install` 安装插件；`ida-pro-mcp --config` 输出客户端 JSON 配置；无头 `uv run idalib-mcp --host 127.0.0.1 --port 8745 <exe>` 或 `--stdio`；SSE `uv run ida-pro-mcp --transport http://127.0.0.1:8744/sse`。
- 限制: 依赖商业 IDA Pro（idalib 需全局激活）；作者已推荐改用官方 Hex-Rays IDA MCP；LLM 对混淆代码/进制换算易错，需配合 int_convert 工具。
- 验证: 文档/源码分析（仅采集 README，未安装运行）。