# google/bindiff

- 来源: https://github.com/google/bindiff
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/google/bindiff/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:21+08:00
- 能力: 开源二进制文件比较工具（Apache-2.0，Google 2011-2026）。快速发现反汇编代码的异同：比较 x86/MIPS/ARM/PowerPC 等架构二进制；识别不同二进制中的相同/相似函数；在多个版本反汇编间移植函数名/注释/局部名；检测同一函数两变体的差异。用于漏洞补丁定位、符号/注释移植、跨版本变更跟踪。依赖独立反汇编器（IDA Pro / Binary Ninja / Ghidra）。
- 用法:
  - 快速: 从 releases 下载预编译包
  - 构建: 需 BinExport 12、Boost 1.83+、CMake 3.14+、Ninja、GCC15/Clang 或 VS2022；`cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release && cmake --build build --config Release`
  - 无 IDA: 配置加 `-DBINEXPORT_ENABLE_IDAPRO=OFF`
  - Java GUI: 需 yFiles(2.x) 与 Gradle 6.x + Java 11，`gradle shadowJar` 生成 bindiff-ui-all.jar
- 限制: 需单独反汇编器；Java GUI 依赖商业库 yFiles；构建依赖较重。
- 验证: README 含概述、用例、Quickstart、codemap、构建步骤（native/Java）、许可与论文链接，内容完整。
- 验证状态: 文档/源码分析