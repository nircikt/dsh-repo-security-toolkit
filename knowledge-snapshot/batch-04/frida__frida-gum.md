# frida/frida-gum

- 来源: https://github.com/frida/frida-gum
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/frida/frida-gum/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:18+08:00
- 能力: Gum —— 用 C 写的跨平台插桩与内省库，被 frida-core 通过 GumJS 绑定消费。提供 inline hook（Interceptor）、隐蔽代码追踪（Stalker）、内存访问监控（MemoryAccessMonitor）、进程/线程/模块内省、导入导出符号、内存扫描、DebugSymbol、Backtracer、内核态（iOS）、macOS 进程外动态链接器（Gum.Darwin.Mapper）、多架构代码生成（X86/Arm/Thumb/Arm64/Mips Writer）与代码重定位、堆分配跟踪与性能分析。
- 用法:
  - 构建: `./configure --enable-gumpp --enable-gumjs --enable-tests`（Windows 用 configure.bat）后 `make`
  - 测试: `make test` 后 `./build/tests/gum-tests`（可 `-p /Core/Interceptor/attach_one` 指定用例）
  - 静态链接 devkit 从 frida releases 下载
- 限制: 底层库，面向需要细粒度控制的开发者；构建依赖完整工具链；内核态仅 iOS。
- 验证: README 列出能力清单、构建/测试命令与头文件链接，内容完整。
- 验证状态: 文档/源码分析