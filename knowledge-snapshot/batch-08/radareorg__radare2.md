# radareorg/radare2

- 来源: https://github.com/radareorg/radare2
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:19+08:00
- 能力: 自由逆向框架（r2 是 radare 的完整重写）。库/工具/插件集，内嵌 JS 解释器或 r2pipe 脚本；可编辑本地文件、查看内核内存、本地或远程 gdb/windbg 调试；支持分析/模拟/调试/修改/反汇编任意二进制。极广架构与文件格式/文件系统支持；r2pm 包管理器；大量插件（iaito、r2ghidra、r2frida、r2ai、r2yara、r2flutter、r2unity 等）。
- 用法: `git clone https://github.com/radareorg/radare2 && radare2/sys/install.sh`（或 meson/ninja、pip r2env）；`r2 /bin/ls` → `aaa`/`afl`/`pdf`/`agf`；`r2pm -Uci <pkg>` 装插件。
- 限制: LGPLv3（各插件许可不同，`r2 -Lj` 查看）；Windows 需 meson+msvc/mingw；master 当前 6.2.7。
- 验证: HTTP 200，README 含安装/用法/插件/支持平台架构长列表。