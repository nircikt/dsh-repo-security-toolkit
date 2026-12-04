# androguard/androguard

- 来源 URL: https://github.com/androguard/androguard
- 采集方式: web_fetch https://raw.githubusercontent.com/androguard/androguard/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: Android 逆向与渗透 Python 工具集（Androguard 5）。APK/DEX 分析（包信息/权限/类/方法/字符串 apkparser-ag、dexparser-ag、axml）、Dalvik 反汇编与 CFG（dex-bytecode）、Java 反编译（dex-decompiler，方法/类/整包）、交叉引用与漏洞扫描（findrefs、scan_vulns、方法仿真）、原生 ARM64 反汇编/反编译、APK 补丁（decode/build）、LLM 集成（Claude Code skills + androguard-mcp MCP server）、MASTG demo 覆盖。CLI + 高层 Application API + MCP。
- 用法要点: 从仓库安装（非 PyPI 4.1.4）：`pip install -e .`（可选 [disasm]/[decompile]/[arm]/[patch]/[full]/[mcp]，需 Rust 工具链）；CLI `androguard -i my.apk`（摘要）、`--list-classes/--list-methods`、`--disasm --class X --method Y`、`--decompile-method 'pkg.Cls#m'`、`--findrefs string --findrefs-value password`、`--scan-vulns`、`--emulate`、`--decode-project`；Python `from androguard import Application`；MCP `androguard-mcp`（open_apk→session_id→list_classes/find_refs/decompile_method/scan_vulns）。
- 限制: 5.0 与 3.3.5 差异大、部分功能移除；可选功能需 Rust 编译与 extras；文档部分过时；Python 3.14 需 PYO3 前向兼容标志。
- 验证状态: ok（README 完整抓取）