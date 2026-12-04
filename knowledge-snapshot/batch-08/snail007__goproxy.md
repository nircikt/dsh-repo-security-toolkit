# snail007/goproxy

- 来源: https://github.com/snail007/goproxy
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:52+08:00
- 能力: 高性能代理工具箱。HTTP/HTTPS/SOCKS5/SS/WebSocket/TCP/UDP 代理、游戏盾/游戏代理；正向/反向/透明代理、内网 NAT 穿透、SSH 中转、TLS/KCP 加密传输、协议转换（sps：http(s)/socks5/ss 互转）、抗污染 DNS 代理、API 认证、限速、连接数限制、负载均衡与高可用（roundrobin/leastconn/leasttime/hash/weight）、域名/端口/客户端 IP 黑白名单、指定出口 IP、多端口/端口范围监听、iptables 透明代理、域名嗅探、自定义加密(AES256)+压缩。配套 ProxyAdmin Web 控制台、桌面版、Android 版、SDK。
- 用法: Linux64 一键 `bash -c "$(curl -s -L .../install_auto.sh)"`（root），配置目录 /etc/proxy；或下载 Release + `install.sh`；`proxy http -t tcp -p ":38080"`、`proxy socks ...`、`proxy sps ...`；`proxy @configfile.txt` 用配置文件；`--daemon`/`--forever`/`--log` 守护。
- 限制: GPLv3（作者采用源码延迟发布策略以遏制不合规二次开发）；高级功能（认证等）属商业版；免费版不含部分参数。
- 验证: HTTP 200，README 含功能列表、安装与大量子命令示例。