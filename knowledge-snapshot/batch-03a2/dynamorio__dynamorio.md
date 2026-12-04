# dynamorio/dynamorio

- 来源: https://github.com/dynamorio/dynamorio
- 采集方式: raw HEAD README（HTTP 200，README.md）
- 时间: 2026-12-04T08:05:00+08:00
- 能力: DynamoRIO —— 运行时代码操纵系统，在程序执行时对任意代码进行转换；提供 IA-32/AMD64/ARM/AArch64 指令操纵库，运行于 Windows/Linux/Android，支持程序分析、profiling、插桩、优化与翻译；衍生出 WinAFL、Dr. Memory、drmemtrace/drcachesim、drcov、drstrace、drltrace、Dr. Fuzz 等工具。BSD 许可。
- 用法: 从 dynamorio.org 下载 Windows/Linux 二进制包；通过其 API 构建自定义动态工具（分析/插桩/翻译），API 文档见 dynamorio.org/page_user_docs.html。
- 限制: macOS 支持尚在进展中；需要受支持架构（IA-32/AMD64/ARM/AArch64）与受支持操作系统；API 面向工具开发者，非即用型调试器。
- 验证: raw HEAD README.md 返回 HTTP 200，正文含 “runtime code manipulation system” 与衍生工具列表。
