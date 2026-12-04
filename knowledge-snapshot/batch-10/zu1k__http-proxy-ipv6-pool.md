# 知识卡片：zu1k/http-proxy-ipv6-pool

- 来源：https://raw.githubusercontent.com/zu1k/http-proxy-ipv6-pool/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:58:00+08:00

## 能力
Http Proxy IPv6 Pool：让每个请求来自不同 IPv6 地址的 HTTP 代理。前提是把整个 IPv6 子网路由到服务器，配合 ndppd 做 NDP 代理、`ip_nonlocal_bind` 绑定任意地址，即可用 `curl --interface <IP>` 验证不同出口，再经本项目代理轮换出口。

## 用法要点
- 前置：服务器有一个 IPv6 子网（如 Vultr），拿到子网前缀与网卡名（如 `public-ip-.../64`、`enp1s0`）。
- 配置：`ip route add local <子网> dev <网卡>`；`sysctl net.ipv6.ip_nonlocal_bind=1`；安装 ndppd 并编辑 `/etc/ndppd.conf`（`proxy <网卡> { rule <子网> { static } }`），`service ndppd restart`。
- 验证：`curl --interface <某IPv6> ipv6.ip.sb` 返回不同地址；`while true; do curl -x http://127.0.0.1:51080 ipv6.ip.sb; done` 观察轮换。

## 限制
- 许可证 MIT。
- 需要真实可用的 IPv6 子网与 NDP 环境，配置不当会影响网络。
- 面向本人授权的出口/代理测试。
- 未在本机部署（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机部署（shell 不可用）。