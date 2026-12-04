# jonathansalwan/triton

- 来源: https://github.com/jonathansalwan/triton
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/jonathansalwan/triton/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 动态二进制分析库，用于构建程序分析工具、自动化逆向、软件验证与代码模拟。
- 动态符号执行、动态污点分析、x86/x86-64/ARM32/AArch64/RISC-V 32/64 的 AST 语义表示。
- 表达式合成、SMT 简化、LLVM 与 Z3 互转、Z3/Bitwuzla SMT 求解接口。
- C++ 与 Python API，支持 pip 安装（`pip install triton-library`）。

## 用法
- pip：`pip install triton-library`。
- 源码构建：克隆后 `mkdir build && cmake .. && make -j3 && sudo make install`。
- 完整能力：`cmake -DLLVM_INTERFACE=ON -DCMAKE_PREFIX_PATH=$(llvm-config --prefix) -DBITWUZLA_INTERFACE=ON ..`。
- Python 快速上手：`TritonContext(ARCH.X86_64)` → 设寄存器/符号化 → `ctx.processing(Instruction(...))` → `getModel(...)` 求解。
- Windows 可用 CMake 生成 sln 或 `setup.py` 构建；vcpkg 亦支持。

## 限制
- README 自述为「part-time project」，不保证完全可靠。
- 依赖 capstone、boost、python、z3、bitwuzla、llvm 等，构建环境要求较高。
- 面向符号执行/逆向研究，非开箱即用的 GUI 工具。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
