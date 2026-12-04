# ashenoneye/fridaantirootdetection

- 来源 URL: https://github.com/ashenoneye/fridaantirootdetection
- 采集方式: web_fetch https://raw.githubusercontent.com/ashenoneye/fridaantirootdetection/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 绕过常见 root 检测的 Frida 脚本（antiroot.js / antiroot.py），检测手法集合持续完善中。
- 用法要点: 直接用 JS `frida -UF -l antiroot.js`；或用 Python 开启 child-gating：修改 target 变量后 `python antiroot.py`。
- 限制: README 极简；root 检测手法多样，覆盖不全；需 Frida 环境；可能随目标检测更新失效。
- 验证状态: ok（README 完整抓取，内容较短）