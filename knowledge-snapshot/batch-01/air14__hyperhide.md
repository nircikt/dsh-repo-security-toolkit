# air14/hyperhide

- 来源 URL: https://github.com/air14/hyperhide
- 采集方式: web_fetch https://raw.githubusercontent.com/air14/hyperhide/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 基于 Hypervisor 的开源 Anti-Anti-Debug 插件（x64dbg/x32dbg）。用 Intel EPT hook 32+ 个 syscall/函数（PEB BeingDebugged/NtGlobalFlag、Heap Flags、Process/Thread Flags、KUserSharedData、KiExceptionDispatch、NtQueryInformationProcess/Thread、NtQuerySystemInformation、NtSetContextThread/GetContextThread、NtUserFindWindowEx 等）隐藏调试器。
- 用法要点: 需 WDK + VS2019 编译；`bcdedit /set testsigning on` 开测试签名并重启；把 HyperHideDrv.sys 与 airhv.sys 放 C:\Windows\System32\drivers，管理员运行 Scripts\create.bat 再 on.bat；32 位拷 HyperHide.ini+HyperHide.dp32 到 x32\plugins，64 位拷 .dp64 到 x64\plugins；DebugView 验证。仅 x64、仅 Intel VT-x/EPT、Win7+。
- 限制: 仅 x64 + Intel；需测试签名模式与驱动加载；绝不可在生产系统运行，用虚拟机；部分选项附加/启动进程时不可用。
- 验证状态: ok（README 完整抓取）