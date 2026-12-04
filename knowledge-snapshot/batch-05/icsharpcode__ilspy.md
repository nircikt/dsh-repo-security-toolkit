# icsharpcode/ilspy

- 来源: https://github.com/icsharpcode/ilspy
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/icsharpcode/ilspy/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 开源、跨平台的 .NET 程序集浏览器与反编译器，桌面 UI 基于 Avalonia，运行于 Windows/Linux/macOS。
- 反编译到 C#、整项目反编译；可从 NuGet feed、运行中进程（Windows）、磁盘与 GAC 打开。
- 类型/方法/属性搜索、超链接导航、书签、基/派生类型导航、程序集元数据浏览器。
- BAML→XAML 反编译、ReadyToRun 支持、插件扩展。
- 多前端：VS 2022/2026 F12 反编译、VS/VS Code 扩展、`ilspycmd` dotnet 工具、NuGet 包、PowerShell cmdlet。

## 用法
- 下载 release 或 CI 构建；Windows 用 Visual Studio 打开 `ILSpy.slnx` 构建。
- Unix/Mac：`dotnet build ILSpy.Desktop.slnf`（桌面）或 `ILSpy.XPlat.slnf`（CLI/PowerShell）。
- `dotnet tool install ilspycmd` 使用命令行反编译。

## 限制
- 许可证：MIT。
- 构建依赖 .NET 10.0/11.0 SDK、Visual Studio 工作负载，环境要求较高。
- 仅反编译 .NET 程序集，不处理原生二进制。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
