# 知识卡片：x64dbg/x64dbg

- 来源：https://raw.githubusercontent.com/x64dbg/x64dbg/development/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:30:00+08:00

## 能力
Windows 开源二进制调试器，面向恶意软件分析与无源码可执行文件逆向。插件系统完善（plugins.x64dbg.com）。

## 用法要点
- 下载：GitHub Releases 或 SourceForge 快照，解压到用户可写目录。
- 可选 `x96dbg.exe` 注册 shell 扩展并创建桌面快捷方式。
- 32 位用 `x32\x32dbg.exe`，64 位用 `x64\x64dbg.exe`，不确定用 `x96dbg.exe` 选择架构。
- 可自行编译（见 wiki: Compiling-the-whole-project）。

## 限制
- 许可证未在 README 中明确标注（需查 LICENSE）。
- 仅 Windows 平台。

## 验证
- README 原文已落盘（本文件）。
- 未在本机安装运行（shell 不可用）。