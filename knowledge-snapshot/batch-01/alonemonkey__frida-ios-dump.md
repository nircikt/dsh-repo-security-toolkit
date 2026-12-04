# alonemonkey/frida-ios-dump

- 来源 URL: https://github.com/alonemonkey/frida-ios-dump
- 采集方式: web_fetch https://raw.githubusercontent.com/alonemonkey/frida-ios-dump/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 从越狱设备导出解密 IPA（Python + Frida）。枚举已安装 App、spawn/attach、注入 agent（frida-objc-bridge 由 frida.Compiler 打包）、并行下载二进制与资源、保留目录结构/权限/符号链接、打包为 IPA（cryptid 1→0）。支持 USB（默认，经 Frida USB 通道直连设备 SSH 22 端口）与 remote（--remote HOST[:PORT]）传输、SSH 别名/密钥、多设备 --device-id、详细诊断 -v、超时 --agent-timeout/--transfer-timeout。
- 用法要点: 越狱设备装 Frida（主机与设备同版本 17.23.3）+ SSH；`python3 -m venv .venv && pip install -r requirements.txt && npm install`；`python dump.py 'Display name'` 或 `python dump.py Bundle.identifier`；`-l` 列表；`-p 44` 指定 SSH 端口；`-H alias` 用 ~/.ssh/config 别名；`--remote 192.168.1.50:27042`；默认 root/alpine，`-u mobile -P` 或 `-K key`。Windows PowerShell 用 .\.venv\Scripts\python.exe。
- 限制: 需越狱 + Frida + SSH；主机/设备 Frida 版本须匹配；Windows 主机完整流程未充分测试；保持设备解锁。
- 验证状态: ok（README 完整抓取）