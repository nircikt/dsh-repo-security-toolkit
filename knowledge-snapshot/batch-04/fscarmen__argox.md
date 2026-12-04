# fscarmen/argox

- 来源: https://github.com/fscarmen/argox
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/fscarmen/argox/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:18+08:00
- 能力: Argo + Xray 一键部署脚本，在任意 Linux VPS 上部署 Xray，支持 12 种协议自由组合（VLESS Reality Vision/gRPC、Hysteria2 含 Realm、VLESS/VMess/Trojan/Shadowsocks + WS、XHTTP HTTP/1.1 CDN、XHTTP H2 Reality、XHTTP H3 Direct、Trojan Direct、SS2022 Direct），Argo 隧道与直连两形态，5 大客户端订阅自动适配（V2rayN/Clash Meta/小火箭/Throne/sing-box），动态订阅、WARP 链式解锁 ChatGPT、实时流量统计。
- 用法:
  - 交互: `bash <(wget -qO- https://raw.githubusercontent.com/fscarmen/argox/main/argox.sh)`
  - 极速安装: 中文 `-l` / 英文 `-k`
  - 管理: `-t` 换隧道、`-d` 换优选/SNI、`-r` 增删协议、`-n` 节点/流量、`-a/-x` 开关 Argo/Xray、`-b` 升级内核/BBR、`-v` 同步、`-u` 卸载、`-f` 非交互参数文件
  - 长参数: `--LANGUAGE --CHOOSE_PROTOCOLS --START_PORT --SERVER_IP --CDN --UUID --ARGO_DOMAIN --ARGO_AUTH` 等
- 限制: 仅供学习了解、非盈利，下载后 24h 内删除、不得商用；须遵守服务器所在地与用户所在国法律法规；作者不对不当行为负责。
- 验证: README 极详尽（协议矩阵、参数表、目录结构、订阅说明、更新日志），内容自洽。
- 验证状态: 文档/源码分析