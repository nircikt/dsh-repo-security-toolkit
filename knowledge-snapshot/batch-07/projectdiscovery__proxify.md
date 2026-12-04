# projectdiscovery/proxify

- 来源: https://github.com/projectdiscovery/proxify
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/projectdiscovery/proxify/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:52+08:00
- 能力: 「瑞士军刀」代理，快速部署。拦截/篡改 HTTP/HTTPS 及非 HTTP 流量，支持隐形/厚客户端、TLS MITM（客户端/服务端证书）、上游 HTTP/SOCKS5 代理、内嵌 DNS 服务器与域名映射、DSL 过滤/匹配替换、全量流量 dump（JSONL/YAML/Files）、插件解码特定协议（XMPP/SMTP/FTP/SSH）、replay 工具把 dump 流量导入 Burp（设 proxify 为上游）。
- 用法: `go install github.com/projectdiscovery/proxify/cmd/proxify@latest` 或下二进制；`proxify`（HTTP 8888）/`proxify -http-addr :1111`；`-http-proxy http://127.0.0.1:8080` 转上游 Burp；`-request-dsl "contains(request,'firefox')"` 过滤；`-request-match-replace-dsl "replace(request,'firefox','chrome')"` 改写；`-pt` TLS 直通；CA 在 ~/.config/proxify/，`http://proxify/cacert` 导出。
- 限制: MITM 需信任 CA；仅供授权测试；replay 依赖 DNS 劫持配合。
- 验证: 文档/源码分析（仅采集 README，未运行）。