# hasherezade/tiny_tracer

- 来源: https://github.com/hasherezade/tiny_tracer
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/hasherezade/tiny_tracer/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:22+08:00
- 能力: 基于 Intel Pin 的追踪工具。追踪 API 调用（含所选函数输入输出）、定义的本地函数与静态链接库函数、所选指令（RDTSC/CPUID/INT）、内联系统调用（含所选 syscall 参数）、被追踪模块的节间跳转（有助于找加壳模块 OEP）、定义代码片段中执行的指令。可规避部分已知 anti-debug/anti-VM 技术。输出 .tag 格式报告（RVA;traced event），可导入其他分析工具。
- 用法:
  - 构建: Intel Pin 4.2 测试通过，Windows/Linux 构建见 Wiki；也可用 AppVeyor 预编译 Artifacts
  - 辅助: 用 YoavLevi/IAT-Tracer 自动生成 API 参数追踪的 params.txt
- 限制: 需禁用内核调试（kdb_check.exe 检查，Windows Defender 可能误报需加排除）；Pin 3.20 起不再支持旧版 Windows（<8 用 Legacy Build）；详细用法在 Wiki。
- 验证: README 含能力清单、.tag 样例、构建说明、注意事项，自洽。
- 验证状态: 文档/源码分析