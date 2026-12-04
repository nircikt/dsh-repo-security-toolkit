# avast/retdec

- 来源 URL: https://github.com/avast/retdec
- 采集方式: web_fetch https://raw.githubusercontent.com/avast/retdec/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 基于 LLVM 的可重定向机器码反编译器；支持 ELF/PE/Mach-O/COFF/AR/Intel HEX/raw；x86/ARM/MIPS/PIC32/PowerPC (32) 与 x86-64/ARM64 (64)；静态分析、编译器/加壳检测、指令解码、静态链接库签名剔除、DWARF/PDB 调试信息、C++ 类层次/RTTI/vtable 重建、符号 demangle、函数/类型/高层结构重建、内置反汇编器、输出 C 与类 Python 语言、调用图/控制流图/统计。
- 用法要点: 下载预编译包或源码 CMake 构建；`retdec-decompiler <binary>`（Windows 为 retdec-decompiler.exe）；可选 UPX 解包与 Graphviz 图；CMake `find_package(retdec 5.0)` 用库；Docker 构建/运行支持。
- 限制: 项目处于有限维护模式（资源不足，issue 响应延迟最长一季度）；安装占 5-6GB 磁盘；FreeBSD 实验性；无预编译 FreeBSD ports。
- 验证状态: ok（README 抓取成功，HTTP 200）