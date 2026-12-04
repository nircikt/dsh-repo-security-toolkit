# capstone-engine/capstone

- 来源 URL: https://github.com/capstone-engine/capstone
- 采集方式: web_fetch https://raw.githubusercontent.com/capstone-engine/capstone/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 多架构反汇编框架（ARM/AArch64/Alpha/ARC/BPF/EVM/LoongArch/HPPA/M68K/M680X/Mips/MOS65XX/PPC/RISC-V/SH/Sparc/SystemZ/TMS320C64X/TriCore/Wasm/XCore/X86(16/32/64)/Xtensa）；架构中立简洁 API、指令细节（decomposer）、隐式寄存器读写语义、纯 C 实现、多语言绑定（Python/C#/Java/Go/Rust/NodeJS 等）、线程安全、可嵌入固件/内核、高性能、BSD 许可。
- 用法要点: 见 BUILDING.md 编译安装；Python `pip install capstone`；`Cs(CS_ARCH_X86, CS_MODE_64)` 等；文档 docs/README、docs/ARCHITECTURE.md；fuzz 在 suite/fuzz。
- 限制: 仅反汇编（不含反编译/符号执行）；需自行组合实现分析逻辑。
- 验证状态: ok（README 抓取成功，HTTP 200）