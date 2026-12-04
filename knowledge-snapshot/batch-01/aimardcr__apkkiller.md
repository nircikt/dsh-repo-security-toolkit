# aimardcr/apkkiller

- 来源 URL: https://github.com/aimardcr/apkkiller
- 采集方式: web_fetch HEAD README.md 404 → web_fetch https://api.github.com/repos/aimardcr/apkkiller/readme (HTTP 200, base64 解码；实际文件 docs/README.md，分支 master)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 安卓应用安全检测绕过方法（非工具）。用 JNI + 反射绕过签名校验、完整性校验等。通过反射修改 [AppBindData]、[LoadedApk]、[ApplicationInfo] 等类的字段（APK 路径、签名、APK 安装器信息等）来伪造当前应用信息。README 为方法说明文档。
- 用法要点: 1) 用 APKSignReader 获取目标原始签名；2) 改 APKKiller.h 的 apk_signatures；3) 构建 APKKiller 为 APK；4) 反编译两者；5) 拷贝 com/kuro 的 smali 到目标 smali；6) 拷贝 libs（同 ABI）；7) 在目标入口（attachBaseContext/onCreate）调用 Start；8) 拷贝原始 APK 到 assets/orig.apk；9) 编译测试。
- 限制: 不保证绕过所有 App/游戏安全；README 在 docs/README.md 故 HEAD 404 走 API；仅供教育用途；需手工改 smali 与签名。
- 验证状态: ok（经 api.github.com 回退获取，base64 解码成功）