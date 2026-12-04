# dynamorio/dynamorio

## 元数据
- **仓库**: dynamorio/dynamorio
- **区间**: batch-03 第 104 个（84–125）
- **来源**: https://raw.githubusercontent.com/dynamorio/dynamorio/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: BSD（源码主要 BSD 许可）

## 能力
- DynamoRIO：运行时代码操纵系统，支持在程序执行过程中对任意部分做代码转换；提供接口构建动态工具，用于程序分析与理解、性能剖析、插桩、优化、翻译等。
- 与多数动态工具系统不同，不限于插入 callout/trampoline，允许通过强大的 IA-32/AMD64/ARM/AArch64 指令操纵库对应用程序指令做任意修改。
- 高效、透明、全面地操纵未修改应用，运行在原生操作系统（Windows、Linux、Android）与商用 IA-32/AMD64/ARM/AArch64 硬件；macOS 支持进行中。
- 基于 DynamoRIO 的知名工具：Arm Instruction Emulator (ArmIE)、WinAFL（Windows 模糊测试，作插桩与代码覆盖引擎）、DrCCTProf、VClinic、GWPSan。
- 发布包内置工具：
  - Dr. Memory（内存调试）
  - drmemtrace 跟踪与分析框架（在线多进程、离线指令与内存地址跟踪）：drcachesim 缓存模拟器、TLB 模拟、重用距离/时间、操作码混合、函数调用跟踪
  - drcpusim（遗留处理器模拟器）、drstrace（Windows 的 strace）、drcov（代码覆盖）、drltrace（库跟踪）、memtrace/memval/instrace/bbbuf（内存地址/值/指令/基本块跟踪）、inscount（指令计数）
  - Dr. Fuzz（动态模糊测试）、drdisas（反汇编）
  - 更多 API 样例：操作码计数、分支插桩等
- 自定义工具开发：API 抽象底层基础设施，工具作者专注分析/修改运行时代码流；API 文档在发布包与在线站点；提供教程幻灯片。
- 下载：Windows/Linux 二进制包免费；源码 BSD 许可。

## 用法
- 从官网 https://dynamorio.org/page_download.html 下载 Windows/Linux 二进制包安装。
- 用 DynamoRIO API 编写自定义动态工具（分析、插桩、优化、翻译）；参考 API 文档与样例。
- 常见工具命令随包提供（如 drcachesim、drcov、drdisas 等）。

## 限制
- macOS 支持尚在"进行中"，非一等公民；Android 支持存在但场景有限。
- 对被分析程序有运行时开销与兼容性影响；对某些反调试/反插桩程序可能失效。
- 面向开发者与研究人员，无图形化一键使用；自定义工具需要 C/C++ 开发能力。
- 无商业支持，问题通过讨论组与 issue 跟踪。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未安装或运行。
