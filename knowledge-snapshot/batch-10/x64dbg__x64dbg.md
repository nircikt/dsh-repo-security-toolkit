# 知识卡片：x64dbg/x64dbg

- 来源：https://raw.githubusercontent.com/x64dbg/x64dbg/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:52:00+08:00

## 能力
x64dbg：开源 Windows 二进制调试器，面向恶意软件分析与无源码可执行文件的逆向工程。功能丰富，含完善的插件系统（plugins.x64dbg.com）。核心组件：调试器核心来自 TitanEngine Community Edition，反汇编用 Zydis，汇编用 XEDParse/asmjit，导入重建用 Scylla，JSON 用 Jansson，压缩用 lz4。

## 用法要点
- 安装：从 GitHub Releases 或 SourceForge snapshots 下载，解压到用户有写权限的位置。
- 可选 `x96dbg.exe` 注册 shell 扩展、加桌面快捷方式。
- 调试 32 位用 `x32\x32dbg.exe`，64 位用 `x64\x64dbg.exe`；不确定用 `x96dbg.exe` 选择架构。
- 自行编译见 wiki「Compiling the whole project」。
- 社区：Discord/Slack/Gitter/Matrix/IRC；插件与文档在 x64dbg.com。

## 限制
- README 未显式写许可证（x64dbg 为 GPLv3，以仓库 LICENSE 为准）。
- 仅 Windows 平台（用户态 x86/x64）。
- 未在本机安装/调试（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机运行（shell 不可用）。