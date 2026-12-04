# dariubs/awesome-proxy

- 来源 URL: https://github.com/dariubs/awesome-proxy
- 采集方式: raw HEAD `README.md` 返回 404 → api.github.com readme（base64，定位到文件名小写 `readme.md`、分支 `master`）→ raw `master/readme.md` (HTTP 200)
- 采集时间: 2026-12-04T08:05:00+08:00
- 能力: Awesome 风格的代理服务器与资源合集（索引型仓库）。按索引组织：What is / Types / Protocols，并分类收录 Forward Proxy（squid、g3proxy）、Reverse Proxy（NGINX、Envoy、Apache、HAProxy、Caddy、Traefik、Pound、relayd、ngrok、Pipy、YARP、Sōzu）、SOCKS Proxy（协议 RFC1928/4，实现 Shadowsocks、Dante、microsocks）、HTTP/HTTPS Proxy（RFC7230，实现 XX-Net、Tinyproxy、mitmproxy、OpenProxy、Privoxy、Tunnelmole）、FTP Proxy（ftp.proxy）、DNS Proxy（dnsmasq），以及 Reverse Proxy 资源（NGINX Open Source/Plus、Envox、Apache、HAProxy、Caddy、Træfɪk、Pound、relayd、ngrok、Pipy、YARP、Sōzu）、SOCKS 资源（Shadowsocks、Dante、microsocks、SHADEOSOCKS、Dante、microsocks）、HTTP 隧道资源（tunnelmole、RFC7230、XX-Net、Tinyproxy、mitmproxy、OpenProxy、Privoxy、mituproxy、OpenProxy、Privoxy）、DNS 代理资源（dnsmasq、dnsmasq）等链接。
- 用法要点: 作为代理技术选型与协议学习索引，按分类查阅链接；无自身工具代码，直接引用各实现项目链接。
- 限制: 纯索引/清单型仓库，不含可运行代码；文件名为小写 `readme.md` 且分支为 `master`，`HEAD/README.md` 与大写路径均 404；收录链接均为外部资源，时效性与可用性依赖上游项目。
- 验证: 经 API 定位小写文件名后 raw 抓取成功 HTTP 200，内容为完整 Awesome 列表结构。
- 验证状态: ok（README 抓取成功，HTTP 200，经 API 兜底）
