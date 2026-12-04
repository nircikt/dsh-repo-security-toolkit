# lauriewired/ghidramcp

- 来源: https://github.com/lauriewired/ghidramcp
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/lauriewired/ghidramcp/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- ghidraMCP：让 LLM 自主逆向工程的 Model Context Protocol 服务器，将 Ghidra 核心功能以 MCP 工具暴露。
- 功能：在 Ghidra 中反编译与分析二进制、自动重命名方法与数据、列出方法/类/导入/导出。
- 形态：MCP Server + Ghidra 插件；支持 headless 模式（PyGhidra 导入分析二进制，无需 Ghidra GUI）。
- 客户端兼容：VS Code、Claude Code 等任意 MCP 客户端。

## 用法
- 前置：Ghidra 12.1.4、uv（或 Python 3.10+）。
- Ghidra 端：下载 release zip → File > Install Extensions → 导入 → 重启 → 启用 GhidraMCPPlugin → 配置端口（默认 8080）。
- MCP 客户端配置：`uvx --from git+https://github.com/LaurieWired/GhidraMCP ghidra-mcp --ghidra-server http://127.0.0.1:8080/`。
- Claude Code：`claude mcp add ghidra -- uvx --from ... ghidra-mcp --ghidra-server http://127.0.0.1:8080/`。
- Headless：`uvx --python 3.13 --from "ghidra-mcp[headless] @ git+..." ghidra-mcp --headless --binary /path/to/target`（需 GHIDRA_INSTALL_DIR）。
- 构建：设置 GHIDRA_INSTALL_DIR，`cd extension && $GHIDRA_INSTALL_DIR/support/gradle/gradlew buildExtension`（Java 21）。

## 限制
- 许可证：Apache 2.0。
- 依赖 Ghidra 12.1.4 与 Java 21（构建），headless 需 Python 3.10-3.13。
- 面向 LLM 辅助逆向，需 MCP 客户端配合。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
