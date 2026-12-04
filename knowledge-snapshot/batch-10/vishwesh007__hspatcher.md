# 知识卡片：vishwesh007/hspatcher

- 来源：https://raw.githubusercontent.com/vishwesh007/hspatcher/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:25:00+08:00

## 能力
HSPatcher：一键通用 Android APK 补丁器（独立 App，无需 root / PC / Xposed）。选 APK → 打补丁 → 安装。支持 split APK（.apks/.xapk/.apkm 自动合并）、从已装应用提取 APK、v1+v2+v3 通用签名（Google apksig）、Manifest 注入。内置 10 个注入模块（设备指纹伪造 DeviceSpoofer、SSL Pinning 绕过 SSLBypass、签名校验绕过 SignatureBypass、去 FLAG_SECURE 截屏 ScreenshotEnabler、网络日志/拦截、Activity 跟踪、调试通知等），并内嵌 Frida Gadget（arm64+arm32）做 SSL/签名/反盗版/截屏/网络监控。

## 用法要点
- 构建要求：Android SDK Build tools 36.1.0 / Platform android-36、PowerShell 7+、Java 17+；可选放置 `libgadget.so`。
- 构建：`pwsh -ExecutionPolicy Bypass -File build.ps1 -Clean` → 产物 `build/HSPatcher.apk`。
- 流水线：aapt2 → javac → d8 → 打包 → zipalign → apksigner(v1+v2+v3)。
- 改补丁：编辑 `patches/smali/in/startv/hotstar/`，重打包 `assets/extra.zip` 后重建。
- 依赖：apksig 8.7.3、ARSCLib 1.3.8（libs/ 已含）。

## 限制
- README 声明「仅用于教育与研究目的，请合理使用」。
- 面向本人自有或明确授权的 App 测试。
- 需 Android 构建环境，未在本机验证构建。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机构建/安装（shell 不可用）。