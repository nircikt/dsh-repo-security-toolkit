# mrexodia/titanhide

- 来源: https://github.com/mrexodia/titanhide
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/mrexodia/titanhide/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:18+08:00
- 能力: Windows 内核驱动，通过 SSDT 挂钩 Nt* 内核函数并篡改返回值，对指定进程隐藏调试器（ProcessDebugFlags/DebugPort/DebugObjectHandle、DebugObject、SystemKernelDebuggerInformation、SystemDebugControl、NtClose 异常、ThreadHideFromDebugger、保护 DRx 硬件断点）。
- 用法: VS2022 + WDK 编译 TitanHide.sln；需先关闭 PatchGuard 与 DSE（EfiGuard/UPGDSED 等），`bcdedit /set testsigning on`；`sc create TitanHide binPath= ... type= kernel`、`sc start TitanHide`；x64dbg 用 TitanHide 插件，VMProtect 3.9.4+ 需改服务名并 `TitanHideName NotTitanHide`。
- 限制: 作者声明不受理安装/崩溃（0x109）类 issue；仅测试于 Win7/8.1/10/XP；严禁在生产系统运行，只在 VM 使用；需关闭 PatchGuard/DSE。
- 验证: 文档/源码分析（仅采集 README，未编译加载）。