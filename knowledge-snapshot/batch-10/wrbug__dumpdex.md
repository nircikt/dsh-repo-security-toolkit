# 知识卡片：wrbug/dumpdex

- 来源：https://raw.githubusercontent.com/wrbug/dumpdex/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:48:00+08:00

## 能力
dumpDex：Android 脱壳插件，需在 Xposed 环境下使用，支持市面上大多数加密壳。运行加固应用后，自动把 dex 文件 dump 到 `/data/data/包名/dump` 目录。项目明确标注「仅供学习用、非成品、可能引起软件崩溃」。

## 用法要点
- 编译环境：Android Studio 3.0。若无法脱壳，需在 `app/src/main/java/com/wrbug/dumpdex/PackerInfo.java` 的 `packages` 字段加入目标应用包名后重新编译安装。
- 支持设备：大多数 Xposed 环境手机，暂不支持模拟器。
- 安装：下载 release APK 或源码编译；激活 Xposed 模块后重启。
- 源码编译：编译安装后，把 `lib/armeabi-v7a/libnativeDump.so` 复制到 `/data/local/tmp/libnativeDump.so` 并 `chmod 777`；arm64 机型再复制 `lib/arm64-v8a/libnativeDump.so` 到 `/data/local/tmp/libnativeDump64.so`（用 adb shell + su）。
- 分支：master 稳定、develop 开发；易开发（DeveloperHelper）已集成 dumpdex 功能。

## 限制
- 仅学习用途，作者明确声明勿用于其他用途；非成品，可能导致崩溃。
- 依赖 Xposed 环境，不支持模拟器。
- APK 不实时更新，最新需自行编译。
- 仅用于本人授权的 App 脱壳学习。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机编译/使用（shell 不可用）。