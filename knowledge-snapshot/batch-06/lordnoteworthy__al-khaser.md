# lordnoteworthy/al-khaser

- 来源: https://github.com/LordNoteworthy/al-khaser
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 分类: 1. 逆向工程工具链与合集

## 能力
PoC "恶意软件" 测试程序（v0.81），用于压测反恶意软件/沙箱/反调试系统的有效性。覆盖：反调试（IsDebuggerPresent、PEB BeingDebugged/NtGlobalFlag、NtQueryInformationProcess 系列、硬件/软件/内存断点、INT 0x2d/1、Trap Flag、TLS callbacks 等）、反注入（模块枚举/LDR 遍历/隐藏模块）、反 dump（抹 PE 头、SizeOfImage）、时序攻击（RDTSC、Sleep 系列、定时器、IcmpSendEcho 等）、人工交互/通用沙箱检测（鼠标、内存/磁盘大小、CPU 核数、沙箱主机名/用户名）、反虚拟化（注册表/文件系统/内存/MAC/虚拟设备/SMBIOS/ACPI/驱动服务/WMI/CPU hypervisor 检测）、反分析工具检测（OllyDBG/IDA/x64dbg/CE/Wireshark/Frida 等）、反反汇编、宏恶意软件、代码/DLL 注入技术（CreateRemoteThread、SetWindowsHookEx、NtCreateThreadEx、APC、RunPE 等）。

## 用法
```
al-khaser.exe --check DEBUG --check TIMING_ATTACKS --sleep 30
al-khaser.exe --check VMWARE --check QEMU
al-khaser.exe -h
```
`--check <type>` 可选 TLS/DEBUG/INJECTION/GEN_SANDBOX/VBOX/VMWARE/VPC/QEMU/KVM/XEN/WINE/PARALLELS/HYPERV/CODE_INJECTIONS/TIMING_ATTACKS/DUMPING_CHECK/ANALYSIS_TOOLS/ANTI_DISASSM；`--sleep/--delay <秒>`。

## 限制
- 仅 Windows；从 Releases 下载 x86/x64 二进制（7z 密码在 release.yml）。
- 用途限于测试自有反恶意软件/沙箱/分析环境，勿在他人系统运行。
- 部分检测项标注 todo 未实现。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未运行。