# mobsf/mobile-security-framework-mobsf

- 来源: https://github.com/MobSF/Mobile-Security-Framework-MobSF
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 4. 移动端逆向

## 能力
Mobile Security Framework（MobSF）是面向 Android、iOS、Windows 应用的安全研究平台，用于移动应用安全、渗透测试、恶意软件分析与隐私分析。提供静态与动态分析，通过 REST API 与 CLI 集成 DevSecOps/CI/CD。静态分析支持 Android（APK/APKS/XAPK/AAB/JAR/AAR/DEX/SO/源码 ZIP）、iOS（IPA/DYLIB/A/ZIP）、Windows（APPX/MSIX/APPXBUNDLE/MSIXBUNDLE）、混合应用（React Native/Expo/Cordova/Ionic/Capacitor/NativeScript 的 JS/TS/Hermes 字节码）。动态分析支持模拟器/仿真器/Corellium/真机上的 Android 与 iOS 应用（含免 root 真机 Frida Gadget），含插桩测试、运行时数据检查与实时 Web 流量分析。提供 mobsf.live 在线静态分析、mobsfscan CI/CD 工具、Slack 支持、企业支持。

## 用法
- Docker: `docker pull opensecurity/mobile-security-framework-mobsf:latest`；`docker run -it --rm -p 8000:8000 ...`；默认账号 mobsf/mobsf
- 文档: https://mobsf.github.io/docs
- CI/CD: mobsfscan；在线: mobsf.live

## 限制
- 许可证 GPL-3.0-only；平台 OSX/Linux/Windows，Python 3.12+。
- 动态分析需 Frida 环境与设备/仿真器；部分平台能力有限。
- Bug/功能请求走 GitHub Issues，支持查询走 Slack。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。