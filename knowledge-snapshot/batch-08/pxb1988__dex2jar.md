# pxb1988/dex2jar

- 来源: https://github.com/pxb1988/dex2jar
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:17+08:00
- 能力: 操作 Android .dex 与 Java .class 的工具集。含 dex-reader/writer（类 ASM 轻量 API）、d2j-dex2jar（.dex→.class 打包成 jar）、smali/baksmali（dex↔smali 反汇编/汇编，支持类型描述符转义）、d2j-decrypt-string。
- 用法: 根目录 `./gradlew distZip` → `dex-tools/build/distributions` 解压 → `sh d2j-dex2jar.sh -f ~/path/to/apk.apk`，输出 `apk-dex2jar.jar`。
- 限制: 项目已迁移到 GitHub（旧 SourceForge/Bitbucket/Google Code 为镜像）；构建产物约 5MB；需 JDK/Gradle。
- 验证: HTTP 200，README 列出四个工具与用法示例。