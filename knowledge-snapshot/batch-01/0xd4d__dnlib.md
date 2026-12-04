# 0xd4d/dnlib

- 来源 URL: https://github.com/0xd4d/dnlib
- 采集方式: web_fetch https://raw.githubusercontent.com/0xd4d/dnlib/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: .NET 模块/程序集读写库（C#）。加载/修改/保存 .NET 程序集与模块，读写 CIL 方法体、元数据表、TypeSig 类型签名、资源、Win32 资源、PDB（Windows/Portable/Embedded），强名/增强强名签名，导出托管方法（DllExport），支持 Mono/Unity 混淆程序集，低层元数据访问（dnlib.DotNet.MD）。
- 用法要点: 用 `ModuleDefMD.Load(path, modCtx)` 打开模块；`module.Write(path)` 保存，C++/CLI 用 `NativeWrite()`；`ModuleWriterOptions.WritePdb=true` 写 PDB；`StrongNameKey`+`InitializeStrongNameSigning` 签名；`Importer` 导入 System.Type/MethodInfo；`SigComparer` 比较类型/方法；`AssemblyResolverFactory` 解析引用。NuGet 包 dnlib。
- 限制: 仅 .NET 程序集；导出方法要求 x86/x64/ARM 等平台且非 AnyCPU、DLL 格式、IL Only 位清除；Windows PDB 只能在 Windows 写；VS 调试器对特定 DebuggableAttribute 值会崩溃需 workaround。
- 验证状态: ok（README 完整抓取）