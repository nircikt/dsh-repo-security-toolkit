# dnspyex/dnspy

## 元数据
- **仓库**: dnspyex/dnspy
- **区间**: batch-03 第 100 个（84–125）
- **来源**: https://raw.githubusercontent.com/dnspyex/dnspy/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: GPLv3

## 能力
- dnSpyEx：dnSpy 的非官方延续项目，.NET 程序集调试器与编辑器，无需源码即可编辑和调试程序集。
- **调试器**：调试 .NET Framework / .NET / Unity 游戏程序集，无需源码；断点、单步、局部变量/监视/自动变量窗口（可保存变量到磁盘或在十六进制编辑器/内存窗口查看）、对象 ID、多进程同时调试、模块加载断点、跟踪点与条件断点、断点导入导出、Just My Code 过滤、调用栈/线程/模块/进程窗口、一等异常断点、C#/VB 表达式求值、动态模块调试（动态方法受 CLR 限制）、输出窗口带时间戳、自解密程序集可用内存映像调试（可强制始终用内存映像）、常见调试器检测绕过。
- **程序集编辑器**：编辑全部元数据；无需源码用 C#/VB + IntelliSense 编辑方法与类；新增方法/类/成员；IL 编辑器做底层 IL 方法体编辑；底层元数据表编辑（内置十六进制编辑器）。
- **十六进制编辑器**：反编译代码地址跳转 IL；反向 F12 跳转；高亮 .NET 元数据与 PE 结构；tooltip 显示字段信息；跳转位置/文件/RVA、元数据 token/方法体/#Blob/#Strings/#US 堆偏移/#GUID 堆索引；Ctrl+F12 跟随引用。
- **其他**：BAML 反编译与反汇编、蓝/浅/深主题（含高对比深色）、书签、C# Interactive 脚本化、按类/方法/字符串搜索、类与方法使用分析/找调用者、多标签与标签组、引用高亮与 Tab/Shift+Tab 跳转、跳转入口点/模块初始化器、元数据 token/行跳转、代码 tooltip、导出为项目。
- 构建：`git clone --recursive`，`./build.ps1 -NoMsbuild` 或 `dotnet build`；调试 Unity 游戏需 dnSpyEx/dnSpy-Unity-mono。
- 依赖开源库：ILSpy 反编译引擎、Roslyn、dnlib、VS MEF、ClrMD、Iced、Newtonsoft.Json、NuGet.Configuration。

## 用法
```powershell
git clone --recursive https://github.com/dnSpyEx/dnSpy.git
cd dnSpy
./build.ps1 -NoMsbuild   # 或 dotnet build
```
从 Releases 下载最新稳定版；调试时加载程序集，设置断点，用 C# Interactive 控制调试器（公开 API 可写扩展）。

## 限制
- 非官方延续项目，与原版 dnSpy 有差异；Unity 调试需额外仓库 dnSpy-Unity-mono。
- 动态方法因 CLR 限制不可调试；动态模块可调试。
- GPLv3 许可，二次分发需注意许可义务。
- 对新版 .NET（如 .NET 8/9）支持以仓库当前构建为准，需关注兼容性。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未在本机安装或运行。
