# dnspyex/dnspy

- 来源: https://github.com/dnspyex/dnspy
- 采集方式: raw HEAD README（HTTP 200，README.md）
- 时间: 2026-12-04T08:05:00+08:00
- 能力: dnSpyEx —— dnSpy 的非官方延续，.NET 程序集调试器与编辑器，无需源码即可调试/编辑 .NET 与 Unity 程序集；含断点/单步/变量窗口、C#/VB IntelliSense 编辑、IL 编辑器、十六进制编辑器、BAML 反编译、多主题、C# Interactive 脚本、调试器检测绕过。依赖 ILSpy、Roslyn、dnlib、ClrMD、Iced，GPLv3。
- 用法: 从 GitHub Releases 下载稳定版；源码构建 `git clone --recursive https://github.com/dnSpyEx/dnSpy.git` 后 `./build.ps1 -NoMsbuild`（或 dotnet build）；调试 Unity 需另配 dnSpyEx/dnSpy-Unity-mono。
- 限制: 仅面向 .NET 生态；因 CLR 限制动态方法不可调试（动态模块可调试）；Unity 调试需额外仓库；GPLv3 许可。
- 验证: raw HEAD README.md 返回 HTTP 200，正文含 “debugger and .NET assembly editor” 与调试器/编辑器功能清单。
