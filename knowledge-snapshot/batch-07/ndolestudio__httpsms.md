# ndolestudio/httpsms

- 来源: https://github.com/NdoleStudio/httpsms
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/ndolestudio/httpsms/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:19+08:00
- 能力: 把 Android 手机变成 SMS 网关的开源服务。向 HTTP API 发请求即触发安卓机发短信，收到的短信可 webhook 转发。含 Web UI（Nuxt/Vuetify）、API（Go/Fiber + CockroachDB，Cloud Run）、Android App（Kotlin）；支持 AES-256 端到端加密、webhook、背压限速、消息过期；提供 Go/Node SDK。
- 用法: 用 Go SDK `htpsms.New(WithAPIKey(...)).Messages.Send(...)` 发短信；自托管 Docker：配 Firebase（FCM+service account+google-services.json）、SMTP、Cloudflare Turnstile，`docker compose up --build`，建 system user，Android Studio 构建 App。
- 限制: 依赖 Firebase/FCM 与安卓真机；AGPL v3；自托管配置较重（Firebase/Turnstile/SMTP）。
- 验证: 文档/源码分析（仅采集 README，未部署）。