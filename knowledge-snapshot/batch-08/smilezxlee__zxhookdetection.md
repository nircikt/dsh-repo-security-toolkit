# smilezxlee/zxhookdetection

- 来源: https://github.com/SmileZXLee/ZXHookDetection
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:52+08:00
- 能力: iOS 安全攻防（越狱检测 / 反 hook / 注入检测）教学项目。攻防成对示例：NSFileManager/stat/DYLD_INSERT_LIBRARIES 越狱检测与 fishhook/Theos 绕过、dladdr 校验 stat 来源反绕过；遍历 _dyld_image 检测非法 dylib 注入；在自建 framework +load 中 fishhook method_exchangeImplementations/method_setImplementation 实现关键方法 hook 检测/阻止/白名单；签名校验（embedded.mobileprovision 公钥）、BundleID 防多开、字符串加密与代码混淆（MJCodeObfuscation）、loadCommand 加载顺序对抗。
- 用法: 以 Objective-C / Logos(Theos/Substrate) / fishhook 代码片段呈现，按 README 分节复现攻防；配 monkeyDev 等工具。
- 限制: 面向 iOS 越狱环境教学；示例为演示用途；部分检测仅适用 Ad Hoc/企业签名。
- 验证: HTTP 200，README 含大量攻防代码与运行日志。