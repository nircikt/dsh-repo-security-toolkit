# qilingframework/qiling

- 来源: https://github.com/qilingframework/qiling
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:17+08:00
- 能力: 高级二进制模拟框架，基于 Unicorn。多平台（Windows/macOS/Linux/Android/BSD/UEFI/DOS/MBR）、多架构（8086/x86/x86_64/ARM/ARM64/MIPS/RISC-V/PowerPC）、多格式（PE/Mach-O/ELF/COM/MBR）；支持 Windows 驱动(.sys)/Linux 内核模块(.ko)/macOS kext（Demigod）；细粒度插桩、VM 级状态保存恢复、反向调试、运行时热补丁；纯 Python 框架，附 qltool CLI。
- 用法: `from qiling import Qiling; Qiling([exe], rootfs).run()`；qltool：`./qltool run -f <bin> --rootfs <dir>`、`./qltool code --os linux --arch arm --format hex -f <shellcode>`；安装见 wiki。
- 限制: GPL v2+；示例 rootfs/二进制需单独下载；Android 交叉编译仅在 Linux 测试过。
- 验证: HTTP 200，README 含 crackme 动态补丁示例与多会议引用。