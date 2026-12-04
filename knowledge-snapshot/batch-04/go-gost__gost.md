# go-gost/gost

- 来源: https://github.com/go-gost/gost
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/go-gost/gost/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:21+08:00
- 能力: GO 语言安全隧道（GO Simple Tunnel v3，ginuerzh/gost 的继任仓库）。多端口监听、多级转发链、多协议、TCP/UDP 端口转发、反向代理与隧道、TCP/UDP 透明代理、DNS 解析/代理、TUN/TAP 与 TUN2SOCKS、负载均衡、路由控制、准入控制、限速限流、插件系统、Prometheus 指标、动态配置、Web API、GUI/WebUI。
- 用法:
  - 二进制: releases 下载；DEB/RPM: `sudo apt install ./gost_<version>_linux_amd64.deb`（amd64v3 需 AVX2）；安装脚本: `bash <(curl -fsSL .../install.sh) --install`；源码: `git clone ... && cd gost/cmd/gost && go build`；Docker: `docker run --rm gogost/gost -V`
  - systemd: 创建 /etc/gost/gost.yml 后 `sudo systemctl enable --now gost`
  - 三种模式: 正向代理 / 端口转发 / 反向代理（隧道+内网穿透）
- 限制: v3 与 v2 配置不兼容（旧版 v2.gost.run）；amd64v3 包需 AVX2 CPU；文档见 gost.run。
- 验证: README 含特性清单、概览、下载安装（多方式）、工具与帮助链接，内容完整。
- 验证状态: 文档/源码分析