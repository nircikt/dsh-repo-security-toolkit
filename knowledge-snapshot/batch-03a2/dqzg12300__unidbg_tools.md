# dqzg12300/unidbg_tools

- 来源: https://github.com/dqzg12300/unidbg_tools
- 采集方式: raw HEAD README（HTTP 200，README.md）
- 时间: 2026-12-04T08:05:00+08:00
- 能力: unidbg —— 使用 unidbg 解决实际问题的案例记录仓库；包含 OLLVM 三种混淆（bcf/fla/str）的解决示例 Java 测试类，以及 trace 打印寄存器逐步变化的流程示例，展示 ARM 原生库（libnative-lib.so）的指令与寄存器追踪效果。
- 用法: 参考 unidbg_tools/unidbg-android/src/test/java/com/ollvm/ 下的 BcfTest.java、FlaTest.java、DestrTest.java 与 com/tracedemo/TraceTest.java，作为 unidbg 脱混淆与寄存器追踪的模板。
- 限制: 案例记录型仓库，非独立可运行工具；依赖 unidbg 主项目；README 为中文、信息有限，需阅读源码；面向 ARM 原生库插桩场景。
- 验证: raw HEAD README.md 返回 HTTP 200，正文含 “本项目主要是使用unidbg解决一些问题时的案例记录” 与 OLLVM 混淆示例路径。
