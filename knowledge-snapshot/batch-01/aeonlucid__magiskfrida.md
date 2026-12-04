# aeonlucid/magiskfrida

- 来源 URL: https://github.com/aeonlucid/magiskfrida
- 采集方式: web_fetch https://raw.githubusercontent.com/aeonlucid/magiskfrida/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: Magisk 模块，开机时以 root 运行 frida-server。刷入 zip 即可让设备每次启动自动拉起 frida-server，便于 Android 动态插桩。
- 用法要点: 从 release 页或用 TWRP/Magisk Manager 刷入对应平台 zip；自行构建：`git clone` → `pip3 install -r requirements.txt` → `python3 build.py`，在同目录生成两份 zip 按架构取用。详见 https://www.frida.re/docs/android/。
- 限制: 需 Magisk 环境与对应架构 zip；frida 版本需与主机端匹配；仅负责开机启动 frida-server，不含脚本。
- 验证状态: ok（README 完整抓取）