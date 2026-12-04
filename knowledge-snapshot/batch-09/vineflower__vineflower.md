# vineflower/vineflower

- 来源: https://github.com/vineflower/vineflower
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: 现代通用 Java/JVM 语言反编译器（Fernflower 系分支，含 ForgeFlower/Quiltflower 血统）。支持 Java 21+（record/sealed/switch 表达式/模式匹配）、干净代码与自动格式化、多线程反编译；库+CLI 双用。
- 用法: CLI `java -jar vineflower.jar <args> <source> <destination>`（source 可为 jar/zip/目录/class）；Gradle 依赖 `org.vineflower:vineflower:<version>`；IDEA 插件替换 Fernflower；`./gradlew build` 构建。1.9+ 需 Java 11，1.11+ 需 Java 17。
- 限制: 见项目许可；PR 提到 develop/1.xx.y 分支。
- 验证: raw HEAD 200。