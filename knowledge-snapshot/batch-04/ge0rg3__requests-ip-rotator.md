# ge0rg3/requests-ip-rotator

- 来源: https://github.com/ge0rg3/requests-ip-rotator
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/ge0rg3/requests-ip-rotator/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:20+08:00
- 能力: Python 库，利用 AWS API Gateway 的巨大 IP 池作为代理，为爬虫/爆破生成近乎无限的伪 IP，绕过基于 IP 的速率限制。自动随机化 X-Forwarded-For（否则 AWS 会回传真实 IP）。请求带唯一 AWS 头（X-Amzn-Trace-Id）易被识别封锁。
- 用法:
  - 安装: `pip3 install requests-ip-rotator`
  - 基本: `gateway = ApiGateway("https://site.com"); gateway.start(); session.mount("https://site.com", gateway); session.get(...); gateway.shutdown()`
  - 自动启停: `with ApiGateway("https://site.com") as g: ...`
  - AWS 认证: 环境变量 AWS_ACCESS_KEY_ID / AWS_SECRET_ACCESS_KEY 或 aws configure
- 限制: 需 AWS 账号与 API Gateway 权限；免费额度每区域前 100 万请求，超出约 $3/百万请求，数据流 $0.09/GB；务必 shutdown() 释放避免持续计费；请求可被识别封锁。
- 验证: README 含安装、简单/高级用法、参数表、计费说明、认证与致谢，内容完整。
- 验证状态: 文档/源码分析