# flaresolverr/flaresolverr

- 来源: https://github.com/flaresolverr/flaresolverr
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/flaresolverr/flaresolverr/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:17+08:00
- 能力: 代理服务器，用于绕过 Cloudflare 与 DDoS-GUARD 防护。基于 Selenium + undetected-chromedriver 启动 Chrome 打开目标 URL，等待挑战解决后回传 HTML 与 cookies；支持会话（sessions.create/list/destroy）、GET/POST 请求、代理、截图、Turnstile token、Prometheus 指标。
- 用法:
  - Docker: `docker run -d --name=flaresolverr -p 127.0.0.1:8191:8191 ghcr.io/flaresolverr/flaresolverr:latest`
  - 请求: `curl -X POST http://localhost:8191/v1 -H 'Content-Type: application/json' --data '{"cmd":"request.get","url":"http://example.com","maxTimeout":60000}'`
  - 会话: `sessions.create` / `sessions.destroy`
- 限制: 浏览器消耗大量内存，低内存机器勿并发多请求；DO NOT 暴露到公网（会被滥用）；验证码求解器当前均不可用；使用 clearance cookie 时 UA 必须匹配；仅 x64 提供预编译二进制。
- 验证: README 含 Docker/源码/二进制安装、完整命令参数表、环境变量表、请求/响应 JSON 样例，文档详尽。
- 验证状态: 文档/源码分析