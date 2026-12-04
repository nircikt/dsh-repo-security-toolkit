# col-e/recaf

- 来源 URL: https://github.com/col-e/recaf
- 采集方式: web_fetch https://raw.githubusercontent.com/col-e/recaf/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 易用的 Java 与 Android 字节码编辑器；多反编译器（CFR/Procyon/Fernflower）可配置、字符串/常量/引用/方法/字节码模式搜索、IDE 式导航（Ctrl+左键/F3、Ctrl+G）、源码级编辑与导出（缺失依赖自动生成库骨架）、字节码汇编器（变量名替槽位、语法即时反馈、控制流可视化、栈/局部变量分析、Java→Bytecode、Snippets）、去混淆（不透明常量/谓词 transformer、批量重命名映射、导出映射）、自动修补反逆向类文件与 zip 解析、脚本/插件自动化（CLI `--input --script`、`--headless` + MCP 插件）。
- 用法要点: 下载 Launcher/快照/独立发布；开发 `gradlew build`（产物 recaf-ui/build/libs/recaf-ui-{VERSION}-all.jar）或 IDE 主类 `software.coley.recaf.Main`；脚本 `java -jar recaf.jar --input <app> --script <script.java>`；文档 recaf.coley.software。
- 限制: Java/Gradle 构建；部分高级去混淆需手工配置 transformer。
- 验证状态: ok（README 抓取成功，HTTP 200）