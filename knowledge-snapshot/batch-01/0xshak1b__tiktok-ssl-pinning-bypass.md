# 0xshak1b/tiktok-ssl-pinning-bypass

- 来源 URL: https://github.com/0xshak1b/tiktok-ssl-pinning-bypass
- 采集方式: web_fetch https://raw.githubusercontent.com/0xshak1b/tiktok-ssl-pinning-bypass/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: TikTok Android SSL Pinning 绕过（补丁 APK 形式，无需 root）。同时击穿 Cronet/TTNet 与 libvcn 视频 CDN 的 pinning；双 ABI（arm64-v8a + armeabi-v7a）；明文捕获登录/OTP/注册、签名头 x-argus/x-gorgon/x-ladon/x-khronos、Ticket Guard、Device Guard、For You feed、视频 CDN、搜索、上传、分析遥测、TikTok Shop、直播等 ByteDance API 面。
- 用法要点: 卸载官方 TikTok（签名冲突）→ 安装 Releases 中补丁 APK → 信任代理 CA（设置→安全→加密与凭据→安装证书→CA 证书）→ 设置 Wi-Fi 手动代理指向 PC IP:端口 → 启动 TikTok。要求 Android 10–14+ ARM 设备 + MITM 代理（Burp/mitmproxy/Reqable/Proxypin）。模拟器需开 ARM 翻译。TikTok 启动时缓存信任，须先装 CA 或强停重启。
- 限制: 仅 TikTok Android v48.0.2 / com.zhiliaoapp.musically；仅 ARM；x86 模拟器需 ARM 翻译层；仅供教育与安全研究，非 TikTok/ByteDance 官方。
- 验证状态: ok（README 完整抓取）