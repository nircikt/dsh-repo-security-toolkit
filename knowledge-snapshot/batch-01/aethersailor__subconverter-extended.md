# aethersailor/subconverter-extended

- 来源 URL: https://github.com/aethersailor/subconverter-extended
- 采集方式: web_fetch https://raw.githubusercontent.com/aethersailor/subconverter-extended/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 增强版订阅转换后端（基于 asdlokj1qpi233/subconverter），面向多代理客户端与订阅格式。Mihomo 为主（clash/clashr 节点解析走 Mihomo 桥、Proxy Provider），并为 Surge/Quantumult X/Loon/Surfboard/Stash 生成原生远程资源，支持 sing-box/Quantum 全配置转换及 ss/ssd/ssr/sssub/v2ray/v2rayn/v2rayng/shadowrocket/trojan/vless/hysteria2/mixed 输出。扩展参数 provider/interval/proxy_direct/ruleprepend/ruleappend/no-resolve/explain；诊断 explain=true 与 /inspect；可选 /dashboard 统计；lan/public/strict 安全级别；Docker/GHCR/Linux 便携/Windows/OpenWrt APK 多分发。
- 用法要点: 公共实例 https://api.asailor.org（/version 查版本）；自托管 `docker run -d --name SubConverter-Extended -p 25500:25500 --restart unless-stopped aethersailor/subconverter-extended:latest`，检查 /version 与 /healthz；请求 `/sub` 带 target 与订阅；扩展参数如 `provider:HK,interval:21600,<url>`、`&explain=true`。
- 限制: 不提供代理节点/订阅；默认 Stash 模板缺 DNS 需客户端开 DNS override 或自定义；lan 默认安全级别直接暴露公网不安全；公共实例不保护订阅密钥；GPL-3.0；声明禁止中国大陆使用。
- 验证状态: ok（README 完整抓取）