# 知识卡片：washi1337/asmresolver

- 来源：https://raw.githubusercontent.com/washi1337/asmresolver/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:25:00+08:00

## 能力
AsmResolver：.NET 库，用于读取、修改、重建 PE（Portable Executable）文件，既支持 Windows 原生 PE，也支持含 .NET 托管元数据的映像。特性：完整访问节/数据目录、IAT 重建与 trampolining、最终 PE 布局完全可控、丰富 Win32 资源（图标/版本信息）、类 System.Reflection 的 .NET 元数据 API（托管/原生/动态方法体、元数据导入克隆、资源序列化、AppHost/SingleFileHost bundle、ReadyToRun R2R）、对畸形/混淆二进制健壮、PDB/PortablePdb 符号读取、跨平台（Windows/*nix，.NET Framework 3.5+ / Standard 2.0 / Core / Mono / NixOS）。

## 用法要点
- 安装：NuGet `AsmResolver`（稳定）或 nightly feed `nuget.washi.dev`；GitHub Releases。
- 编译：`dotnet build`；测试：`dotnet test`（需额外 .NET 运行时；macOS/Linux 需 mono + wine）。
- 文档：docs.washi.dev/asmresolver（含 v5→v6 迁移指南、API Reference）。

## 限制
- 许可证 MIT。
- 面向本人拥有或明确授权的二进制分析/补丁。
- 单元测试需多种 .NET 运行时，未在本机执行。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机 build/test（shell 不可用）。