# credittone/hooker

- 来源 URL: https://github.com/credittone/hooker
- 采集方式: web_fetch https://raw.githubusercontent.com/credittone/hooker/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 基于 Frida 的安卓逆向工作台（命令行）；自动部署 frida-server（无需手动）、通杀脚本（frida 版 JustTrustMe 含 boringssl unpinning、SSL unpinning）、自动化生成 hook 脚本（gs 类/方法/构造）、内存漫游探测 activity/service、嵌入式 webserver（把 App 内能力暴露为 HTTP，支持自定义 patch jar → dex → 路由，MCP 风格 UI 工具）、一键 socks5 无感代理（iptables）、r0capture 抓包、apk_shell_scanner 识别加固、bypass root/frida/VPN 检测、keystore_dump、dump_dex、get_device_info 等 30+ 脚本；日志自动落 `.log`。
- 用法要点: root 安卓机 USB 连接（x86 模拟器不兼容）；Mac/Linux `git clone` → `pip3 install -r requirements.txt` → `python3 hooker.py`（Windows 先装 WSL Ubuntu24.04 + pyenv 3.8.8）；交互命令 `help/gs/attach/spawn/proxy/unproxy/justtrustme/ls/pull/pid/uid/restart/webserver start [patch.jar]`；自定义 frida-server 改 hooker.py 变量。
- 限制: 需 root + 真机；Windows 需 WSL；仅供学习研究（README 免责声明）；x86 模拟器不支持。
- 验证状态: ok（README 抓取成功，HTTP 200）