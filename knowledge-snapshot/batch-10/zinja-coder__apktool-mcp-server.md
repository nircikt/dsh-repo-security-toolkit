# 知识卡片：zinja-coder/apktool-mcp-server

- 来源：https://raw.githubusercontent.com/zinja-coder/apktool-mcp-server/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:58:00+08:00

## 能力
apktool-mcp-server（Zin 逆向 MCP 套件之一）：构建在 apktool 之上的 MCP 服务器，用 LLM（如 Claude）实时逆向分析 Android APK——解包、清单解析、smali 查看/修改、资源处理、漏洞发现。MCP 工具：`decode_apk`、`build_apk`、`get_manifest`、`get_apktool_yml`、`list_smali_directories/files`、`get_smali_file`、`modify_smali_file`、`list_resources`、`get_resource_file`、`modify_resource_file`、`search_in_file`、`clean_project`。

## 用法要点
- 前置：安装 apktool 并 `apktool -version` 验证；下载 release zip 解压，`cd apktool-mcp-server`；用 uv（`curl -LsSf https://astral.sh/uv/install.sh | sh`），可选 `uv venv` + `uv pip install httpx fastmcp`。
- 接入 Claude Desktop：编辑 `claude_desktop_config.json`，`mcpServers` 配 `command: /path/to/uv`、`args: ["--directory","/path/to/apktool-mcp-server","run","apktool_mcp_server.py"]`；Cherry Studio 类似（type stdio）。
- 示例提示：解码 APK、列 smali、搜 `startActivity`、改 smali 插日志、检查 exported 组件等。

## 限制
- 许可证 Apache 2.0（继承 apktool）。
- README 附法律警告：仅用于教育/研究/授权安全评估，禁止未授权逆向与侵权。
- 早期开发阶段，可能有 bug/崩溃。
- 未在本机安装/运行（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机运行（shell 不可用）。