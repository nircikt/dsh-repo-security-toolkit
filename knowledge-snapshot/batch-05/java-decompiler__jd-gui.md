# java-decompiler/jd-gui

- 来源: https://github.com/java-decompiler/jd-gui
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/java-decompiler/jd-gui/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 独立的图形化 Java 反编译工具，显示 CLASS 文件的 Java 源码，可浏览重构后的源码，即时访问方法与字段。
- 提供构建、启动、扩展（IDE 项目生成、外部扩展加载）与卸载说明。

## 用法
- 构建：`git clone` → `cd jd-gui` → `./gradlew build`，产物含 jar/zip/tar/deb/rpm。
- 启动：双击 `jd-gui-x.y.z.jar` 或 `jd-gui.exe`，或 `java -jar jd-gui-x.y.z.jar` / `java -classpath ... org.jd.gui.App`。
- 使用：File > Open File / Recent Files，或拖拽文件。
- 扩展：`./gradlew idea` / `eclipse`，`java -classpath jd-gui...;ext1.jar;ext2.jar org.jd.gui.App`。

## 限制
- 许可证：GNU GPL v3（Copyleft）。
- 面向 Java CLASS/JAR，不处理 Android DEX/APK（需配合 dex2jar 等）。
- 需要 Java 运行环境。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
