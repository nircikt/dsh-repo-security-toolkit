# google/smali

- 来源: https://github.com/google/smali
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/google/smali/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:21+08:00
- 能力: smali/baksmali —— dalvik dex 格式的汇编器/反汇编器（Android 的 Java VM 实现）。语法基于 Jasmin/dedexer，支持 dex 全功能（注解、调试信息、行号等）。本仓库为 JesusFreke/smali 的 Google fork（原仓库不再维护），命名空间由 org.jf 改为 com.android.tools.smali，发布到 Google Maven（smali / smali-dexlib2 / smali-baksmali / smali-util），fork 后首版 3.0.0。
- 用法:
  - 构建（需 OpenJDK 11）: `./gradlew assemble`
  - CLI fat jar: `./gradlew smali:fatJar` 后 `java -jar smali/build/libs/smali-x.y.z-...-fat.jar`
  - 测试: `./gradlew test`
  - Maven 依赖: `com.android.tools.smali:smali:<version>` 等
- 限制: 构建仅支持 OpenJDK 11（更新版本工具链不兼容）；发布流程仅 Google 员工可用；CLI 需先构建 fat jar。
- 验证: README 含 About、构建/测试、发布说明与参考链接，内容完整。
- 验证状态: 文档/源码分析