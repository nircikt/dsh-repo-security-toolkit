# alexjr2/android_dump_dex

- 来源 URL: https://github.com/alexjr2/android_dump_dex
- 采集方式: web_fetch https://raw.githubusercontent.com/alexjr2/android_dump_dex/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: Frida Android Hook 脚本（DumpDex.js），检测多种加固壳（DexProtector、Jiagu360、AppGuard、Secneo、Bangcle、Protectt.ai、Kony、Yidun、AppSealing、Pairip）并 dump 已加载的 Dex 供分析。兼容 arm/arm64，修复 Android 13+ 的 DefineClass not found。
- 用法要点: 目标设备装 Frida + root（推荐）；编辑脚本 `let Pro = "包名"`；`frida -R -f <package_id> -l DumpDex.js`（USB spawn 用 `frida -U -f ...`）；输出如 `[*] DexProtector Found` 与 dump 路径到 /storage/emulated/0/Android/data/<pkg>/。
- 限制: 仅 arm/arm64；需 root 与 Frida 环境；仅供教育研究；部分壳可能需调整。
- 验证状态: ok（README 完整抓取）