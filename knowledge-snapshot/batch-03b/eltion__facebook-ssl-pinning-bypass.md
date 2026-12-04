# eltion/facebook-ssl-pinning-bypass

## 元数据
- **仓库**: eltion/facebook-ssl-pinning-bypass
- **区间**: batch-03b 第 112 个（105–125）
- **来源**: https://raw.githubusercontent.com/eltion/facebook-ssl-pinning-bypass/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:05+08:00（Asia/Singapore）
- **许可证**: 未在 README 声明

## 能力
- 绕过 Android 设备上 **Facebook 应用的 SSL pinning**，支持 ABI：x86、x86_64、armeabi-v7a、arm64-v8a。
- 提供两种落地方式：
  1. **Patched APK（免 root）**：直接安装已补丁的 Facebook APK（按 ABI 分包），替换原应用后不再校验证书。
  2. **Frida 脚本（需 root）**：`frida -U -l facebook-ssl-pinning-bypass.js -f com.facebook.katana --no-pause` 动态挂钩绕过。
- 版本覆盖到 Facebook v417.0.0.33.65；按 ABI 发布三个补丁 APK（x86 / armeabi-v7a / arm64-v8a），releases 提供全部历史版本。
- 配套流量抓包指引：配合 mitmproxy 或 Burp Suite，设置 WiFi 代理或 `adb shell settings put global http_proxy <proxy>` 即可看到解密流量。
- 日志查看：`adb logcat -s "FACEBOOK_SSL_PINNING_BYPASS:V"` 查看脚本日志。

## 用法
- 免 root：卸载已安装的 Facebook（系统应用需 root 才能卸载，此法不适用），再安装对应 ABI 的 patched APK。
- Frida 方式（需 root + frida-server）：`frida -U -l .\facebook-ssl-pinning-bypass.js -f com.facebook.katana --no-pause`。
- 抓包：安装 patched APK → 安装 mitmproxy/Burp → 配置代理（WiFi 或 adb 全局代理）→ 即可解密观察 Facebook 网络流量。
- 查看日志确认绕过生效：`adb logcat -s "FACEBOOK_SSL_PINNING_BYPASS:V"`。

## 限制
- 只针对 Facebook（com.facebook.katana）单一应用，不适用于其他 App；版本随 Facebook 更新需等待新版补丁发布。
- Patched APK 要求先卸载原版；系统预装 Facebook 无法卸载时免 root 方法失效。
- Frida 方式需要 root 与 frida-tools/frida-server 环境。
- 补丁 APK 的合法性/安全风险由使用者承担；未声明许可证。
- 仅解决证书 pinning，不处理反调试、root 检测等其他保护。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
