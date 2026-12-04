# nationalsecurityagency/ghidra

- 来源: https://github.com/nationalsecurityagency/ghidra
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/nationalsecurityagency/ghidra/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:18+08:00
- 能力: NSA 开源的软件逆向工程（SRE）框架，含反汇编、反编译、图视、脚本（Java/Python）等全套分析工具，支持大量处理器指令集与可执行格式，可交互或自动化运行，支持自定义扩展；用于恶意代码分析与漏洞研究。
- 用法: 安装 JDK 25 64-bit，下载 `ghidra_<version>_<release>_<date>.zip` 解压后运行 `./ghidraRun`（Windows `ghidraRun.bat`）或 `support/pyghidraRun`；源码构建需 JDK25 + Gradle 9.1+ + Python3，`gradle -I gradle/support/fetchDependencies.gradle` 后 `gradle buildGhidra`，产物在 build/dist/。
- 限制: 部分历史版本存在已知安全漏洞（见 Security Advisories）；构建依赖较重；官方多平台包为 zip（非 Source Code）。
- 验证: 文档/源码分析（仅采集 README，未安装）。