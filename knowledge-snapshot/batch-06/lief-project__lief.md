# lief-project/lief

- 来源: https://github.com/lief-project/lief
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 分类: 1. 逆向工程工具链与合集

## 能力
跨平台库，用于解析、修改、抽象 ELF / PE / MachO / COFF / OAT / DEX / VDEX / ART 等可执行格式。提供统一 API 访问 sections、symbols、entry point 等内部结构；支持修改（加 section、改符号名等）。扩展能力含 Runtime、DWARF/PDB 调试信息、Objective-C 元数据、Dyld Shared Cache 抽取、反汇编器（AArch64/x86/ARM/RISC-V/Mips/PowerPC/eBPF）与汇编器。提供 Ghidra、BinaryNinja 插件。多语言绑定：C++、Python、Rust、Node.js（非官方）。

## 用法
- C++: `find_package(LIEF REQUIRED)` + `target_link_libraries(my-project LIEF::LIEF)`
- Python: `pip install lief`；`import lief; binary = lief.parse("/usr/bin/ls")`
- Rust: `lief = "1.0.0"` crate
- Homebrew: `brew install lief`

## 限制
- 修改能力并非覆盖所有格式/所有结构（README 用 "some parts" 措辞）。
- Node.js 绑定为社区 AI 生成、非官方。
- 扩展/商业版（LIEF Extended）需 GitHub OAuth。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。许可证 Apache 2.0。