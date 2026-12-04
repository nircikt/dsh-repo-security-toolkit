# httptoolkit/frida-interception-and-unpinning

- 来源: https://github.com/httptoolkit/frida-interception-and-unpinning
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/httptoolkit/frida-interception-and-unpinning/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:23+08:00
- 能力: HTTP Toolkit 出品的移动端 Frida 脚本集（NLnet NGI Zero Entrust 资助），实现 Android/iOS 全自动 HTTPS MitM 拦截：重定向流量到代理（系统设置 + socket 级强制重定向）、注入 CA 证书到系统信任库、patch 大量证书固定（pinning）与证书透明度检查、Android 混淆 pinning 自动检测回补（首次失败触发补丁）、禁用 Root/越狱检测、阻断 HTTP/3（UDP 443）。脚本含 config.js、native-connect-hook.js、native-tls-hook.js（BoringSSL 信任指定 CA 而非完全关闭校验）、android/*（proxy-override、system-certificate-injection、certificate-unpinning(+fallback)、disable-root-detection、flutter pinning 实验性）、ios/*（connect-hook、disable-detection/JailMonkey）。
- 用法:
  - Android: 配置 config.js（CERT_PEM/PROXY_PORT/PROXY_HOST，可用 `adb reverse`），rooted 设备跑 frida-server，然后 `frida -U -l ./config.js -l ./native-connect-hook.js -l ./native-tls-hook.js -l ./android/android-proxy-override.js -l ./android/android-system-certificate-injection.js -l ./android/android-certificate-unpinning.js -l ./android/android-certificate-unpinning-fallback.js -l ./android/android-disable-root-detection.js -f $PACKAGE_ID`
  - iOS: 越狱设备装 Frida（build.frida.re），`frida -U -l ./config.js -l ./ios/ios-connect-hook.js -l ./ios/ios-disable-detection.js -l ./native-tls-hook.js -l ./native-connect-hook.js -f $APP_ID`
  - 仅 unpinning: `frida -U -l ./config.js -l ./android/android-certificate-unpinning.js -f $PACKAGE_ID`
- 限制: 需 root/越狱设备与 Frida；fallback 脚本实验性、不能单独用；Flutter unpinning 实验性；完全混淆应用首个请求可能失败。
- 验证: README 含 Android/iOS 完整起步指南、脚本逐个说明与示例命令，内容详尽自洽。
- 验证状态: 文档/源码分析