# bettercap/bettercap

- 来源 URL: https://github.com/bettercap/bettercap
- 采集方式: web_fetch https://raw.githubusercontent.com/bettercap/bettercap/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: Go 编写的可移植安全框架（红队/逆向/研究）；WiFi 扫描/去认证/PMKID 无客户端关联/WPA 握手捕获、BLE 扫描与读写、2.4G 无线 HID MouseJacking 注入（DuckyScript）、CAN-bus/DBC 解码注入 fuzz、IP 主机探测、ARP/DNS/NDP/DHCPv6 欺骗 MITM、包/TCP/HTTP 级可脚本化代理（JS 插件）、凭证嗅探与协议 fuzzer、快速端口扫描、REST API + WebSocket 事件、Web UI。
- 用法要点: 安装后 `bettercap` 交互式启动（`help`、模块 `wifi.*`/`ble.*`/`hid.*`/`canbus.*`/`net.*`/`http.*` 等）；Docker 镜像 `bettercap/bettercap`；Web UI 通过 `ui.update` 等；模块文档 bettercap.org/modules。
- 限制: 需相应无线/外设硬件与权限（root/驱动）；GPL3；部分攻击仅特定平台/芯片支持。
- 验证状态: ok（README 抓取成功，HTTP 200）