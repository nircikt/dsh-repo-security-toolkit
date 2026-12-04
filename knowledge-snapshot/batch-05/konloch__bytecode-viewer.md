# konloch/bytecode-viewer

- 来源: https://github.com/konloch/bytecode-viewer
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/konloch/bytecode-viewer/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 轻量、用户友好的 Java/Android 字节码查看器、反编译器及更多（Bytecode Viewer / BCV）。
- 拖放即可反编译与搜索 Java Jar 与 Android APK。
- 文件格式：Class、Jar、APK、DEX、XAPK、APKM、WAR、JSP、图像/文本资源等。
- 内置 6 个 Java 反编译器：Krakatau、CFR、Procyon、FernFlower、JADX、JD-GUI；3 个字节码反汇编器（含 Krakatau、Smali/BakSmali 汇编器）。
- APK/DEX 支持（Dex2Jar、Enjarify）、内置 Java 编译器、高级静态搜索、可定制 UI、插件与脚本引擎、恶意代码扫描 API。
- 30+ 语言翻译、跳转声明、可拖拽标签、深色模式、Javap 反汇编、XAPK 支持，修复 CVE-2022-21675。
- 命令行输入支持（-help/-clean/-list/-decompiler/-i/-o/-t/-nowait）。

## 用法
- 安装：从 Releases 下载 `Bytecode-Viewer-2.10.x.jar`，`java -jar Bytecode-Viewer-2.10.x.jar`。
- 使用：拖入 Jar/Zip/Class/APK 等，选择 View Pane 的反编译器，资源列表导航，插件与搜索。
- 编译：`git clone` → `mvn package`。
- 内存不足：`java -Xmx3G -jar BCV.jar`。

## 限制
- 许可证：Copyleft（见 LICENSE）。
- 面向 Java/Android 字节码，不处理原生二进制。
- 大文件需调整堆内存，APK 权限问题需管理员运行。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
