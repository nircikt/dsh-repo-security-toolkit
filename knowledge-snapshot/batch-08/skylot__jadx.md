# skylot/jadx

- 来源: https://github.com/skylot/jadx
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:52+08:00
- 能力: Dex 转 Java 反编译器（命令行 + GUI）。从 APK/dex/aab/apks/apkm/xapk/zip 反编译 Dalvik 字节码为 Java；也反编译 Java 字节码（jar/class/aar）与 smali；解码 AndroidManifest.xml 与 resources.arsc 资源；内置去混淆器；jadx-gui 支持语法高亮、跳转声明、查找引用、全文搜索、smali 调试。插件系统（dex-input/java-convert/kotlin-metadata/rename-mappings/smali-input 等）。
- 用法: 下载 Release 解压 `bin/jadx`(CLI)/`bin/jadx-gui`(GUI)；`jadx -d out classes.dex`；`--deobf` 去混淆、`--single-class` 单类、`--export-gradle` 导出工程；Arch `pacman -S jadx`、macOS `brew install jadx`、Flathub；源码 JDK17+ `./gradlew dist`。
- 限制: Apache 2.0；多数情况无法 100% 反编译，会有错误（见 Troubleshooting）；需 Java 11+（with-jre 包自带）。
- 验证: HTTP 200，README 含特性、下载、完整 CLI 选项与插件说明。