# mubeng/mubeng

- 来源: https://github.com/mubeng/mubeng
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/mubeng/mubeng/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:18+08:00
- 能力: 高性能代理检查器 + IP 轮换器（Go 编写）。可作 HTTP 代理服务器按每 N 请求轮换出口 IP，支持 HTTP/SOCKS4(A)/5 与 Amazon API Gateway；可批量检测代理可用性并按国家/自定义模板输出；支持环境变量模板 `{{VAR}}` 与 uint32 伪随机、Tor 流隔离、daemon 模式、watch 热加载。
- 用法: `mubeng -f proxies.txt --check --only-cc AU,US --output live.txt` 检测；`mubeng -a localhost:8089 -f live.txt -r 10 -m random` 起轮换代理；可作为 Burp Upstream Proxy / ZAP 代理链；`--output-format` 用 fasttemplate 自定义输出；CA 证书经 `http://mubeng/cert` 导出。
- 限制: 代理服务器仅以 HTTP 协议对外（即便后端是 SOCKS）；异步默认不保证第 N+1 请求即轮换，需 `-s/--sync`；Apache-2.0。
- 验证: 文档/源码分析（仅采集 README，未运行）。