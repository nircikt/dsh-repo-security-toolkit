# dqzg12300/unidbg_tools

## 元数据
- **仓库**: dqzg12300/unidbg_tools
- **区间**: batch-03 第 102 个（84–125）
- **来源**: https://raw.githubusercontent.com/dqzg12300/unidbg_tools/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: 未在 README 声明

## 能力
- unidbg 使用案例记录仓库：用 unidbg（安卓 native 库动态分析框架）解决具体问题的案例集。
- 案例（源码位于 `unidbg_tools/unidbg-android/src/test/java/...`）：
  1. OLLVM BCF 混淆解决例子：`com/ollvm/BcfTest.java`
  2. OLLVM FLA 混淆解决例子：`com/ollvm/FlaTest.java`
  3. OLLVM STR 混淆解决例子：`com/ollvm/DestrTest.java`
  4. trace 打印寄存器每一步变化流程的例子：`com/tracedemo/TraceTest.java`
- trace 打印效果示例：逐条输出 `[libnative-lib.so] [0x124cc] [ fd 7b bf a9 ] 0x400124cc: stp x29, x30...`，展示寄存器（x29/x30/sp/x9/x10/w11 等）随指令执行的实时变化，用于分析 native 代码执行流程。
- 定位：unidbg 反混淆（OLLVM 系列）与 trace 调试的实战样例，供学习参考。

## 用法
- 克隆仓库后，按案例目录查阅对应 Java 测试类（BcfTest/FlaTest/DestrTest/TraceTest），在 unidbg 环境中运行，对目标 so 做 OLLVM 混淆还原或寄存器 trace。
- 需要本机 Java 环境与 unidbg 运行环境，具体命令参照源码与 unidbg 上游文档。

## 限制
- README 仅列出案例清单与一段 trace 输出，无安装/运行细节、无参数说明。
- 案例针对 OLLVM（BCF/FLA/STR）混淆，覆盖范围有限；目标 so 更新后偏移与算法可能失效。
- 未声明许可证；依赖 unidbg 上游项目能力与环境。
- 未实测验证案例可运行性。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行 unidbg 实测。
