# mack-a/v2ray-agent

- 来源: https://github.com/mack-a/v2ray-agent
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 分类: 7. 反向代理 / API 中转 / 隧道

## 能力
基于 Bash 的 Xray-core / sing-box 安装与管理脚本（八合一），支持普通主机部署与 Docker Reality 独立部署。多核心（Xray-core、sing-box）；多协议 VLESS（TLS/Reality/XHTTP）、VMess、Trojan、Hysteria2、Tuic、NaiveProxy、AnyTLS、独立 SOCKS5 入站；TLS 经 acme.sh 自动申请续订，Reality 无域名部署；菜单管理用户/配置/核心版本/日志/证书，二维码与节点信息输出；订阅生成管理；分流 WARP/WireGuard、IPv6、SOCKS5、DNS、VMess+WS、SNI 反代；Hysteria2 端口跳跃、域名黑名单、BT/P2P 限制；Docker Reality 免域名部署 VLESS-Reality（Vision/XHTTP）。

## 用法
- 脚本版: `wget -P /root -N --no-check-certificate "https://raw.githubusercontent.com/mack-a/v2ray-agent/master/install.sh" && chmod 700 /root/install.sh && /root/install.sh` → 管理菜单 `vasma`
- Docker 版: `wget ... shell/docker_reality.sh ...` → `vasmad`
- 环境: Linux + root（CentOS/Debian/Ubuntu/Alpine；amd64/arm64）

## 限制
- 需 root、Linux；Docker 版需运行中的 Docker。
- 属跨境代理搭建，使用需遵守当地法律。
- 依赖大量外部脚本/证书服务（acme.sh）。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。许可证 AGPL-3.0。