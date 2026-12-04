# cea-sec/miasm

- 来源 URL: https://github.com/cea-sec/miasm
- 采集方式: web_fetch https://raw.githubusercontent.com/cea-sec/miasm/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 开源（GPLv2）逆向框架；打开/修改/生成 PE/ELF 32/64 LE/BE、汇编/反汇编 X86/ARM/MIPS/SH4/MSP430、中间语言表示语义、JIT 仿真（动态分析/脱壳）、表达式化简自动去混淆、符号执行（SymbolicExecutionEngine）、依赖图/DSE；Python 实现，可用 LLVM/GCC/Clang JIT。
- 用法要点: Python>=3.10 + future + pyparsing>=2.4.1；`pip install .`（extras: cparser/z3/llvm/graph/crypto/all）；`Machine('x86_32')`、`mn.dis/asm`、`lifter_model_call`、`jitter`、`SymbolicExecutionEngine`；测试 `python test_all.py`；Windows IDA 插件加 pyparsing + miasm 目录。
- 限制: 非 Python JIT 后端需 GCC/Clang/LLVM；原生 jitter 编译失败则相关功能不可用（`MIASM_REQUIRE_JIT=1` 可强制）；GPLv2。
- 验证状态: ok（README 抓取成功，HTTP 200）