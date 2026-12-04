# 知识卡片：skylot/jadx

- 来源：https://raw.githubusercontent.com/skylot/jadx/master/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:50:00+08:00

## 能力
Dex 到 Java 反编译器，命令行与 GUI 工具。支持 APK/dex/aab/apks/apkm/xapk/zip，也能反编译 Java 字节码（jar/class/aar）与 smali，解码 AndroidManifest.xml 与 resources.arsc，内置去混淆器。jadx-gui 支持语法高亮、跳转声明、查找用法、全文搜索、smali 调试器。

## 用法要点
- 下载：GitHub Releases 或 nightly.link 不稳定版；解压后 bin 目录运行 `jadx`（CLI）/`jadx-gui`（GUI）。
- 安装：Arch `pacman -S jadx`；macOS `brew install jadx`；Flathub `flatpak install flathub com.github.skylot.jadx`。
- 常用：`jadx -d out classes.dex`、`jadx --log-level ERROR app.apk`、`jadx -Pdex-input.verify-checksum=no app.apk`。
- 反编译模式：`auto`/`restructure`/`simple`/`fallback`；去混淆 `--deobf`；映射文件 `--mappings-path`（Tiny/Enigma/ProGuard 等）。
- 插件：`jadx plugins -i <locationId>` / `-a` 列出可用。
- 源码构建：JDK 17+，`./gradlew dist`。

## 限制
- 许可证 Apache-2.0。
- 多数情况下无法 100% 反编译，会出错，需查 Troubleshooting。
- 需 64-bit Java 11+（with-jre 包除外）。

## 验证
- README 原文已落盘（本文件）。
- 未在本机安装（shell 不可用）。