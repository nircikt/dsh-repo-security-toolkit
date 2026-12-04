# 知识卡片：NationalSecurityAgency/ghidra

- 来源：https://api.github.com/repos/NationalSecurityAgency/ghidra/readme（base64 解码）
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:50:00+08:00

## 能力
NSA 开源软件逆向工程（SRE）框架，含反汇编、汇编、反编译、图形、脚本等。支持多处理器指令集与可执行格式，可交互与自动化运行，可用 Java/Python 开发扩展。

## 用法要点
- 安装：需 JDK 25 64-bit，下载 Ghidra 发布文件（`ghidra_<version>_<release>_<date>.zip`，在 Assets 下载），解压后 `./ghidraRun`（Windows `ghidraRun.bat`），或 PyGhidra `./support/pyghidraRun`。
- 构建：JDK 25 + Gradle 9.1+ + Python 3.9-3.15 + GCC/Clang + make；`gradle -I gradle/support/fetchDependencies.gradle` 或 `./gradlew buildGhidra`。
- 扩展：GhidraDev 插件（Eclipse）或 VSCode；GhidraDev 仅支持完整构建安装。
- 文档：Getting Started、Developer's Guide、Security Advisories。

## 限制
- 许可证 Apache-2.0。
- 存在已知安全漏洞，处理前需读 Security Advisories。
- 仅支持完整构建安装上的 GhidraDev 开发。

## 验证
- README 原文已落盘（本文件）。
- 未在本机安装（shell 不可用）。