# elazarl/goproxy

## 元数据
- **仓库**: elazarl/goproxy
- **区间**: batch-03b 第 109 个（105–125）
- **来源**: https://raw.githubusercontent.com/elazarl/goproxy/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:05+08:00（Asia/Singapore）
- **许可证**: BSD 3-Clause（可商用）

## 能力
- Go（Golang）库：创建自定义 HTTP/HTTPS **代理服务器**，可编程、可定制，面向合理流量规模优化。
- 代理本体就是 `net/http` handler，可叠加任意中间件（panic recover、日志、压缩等），易与任何 HTTP 网络库集成。
- 代理模式：1) 常规 HTTP 代理；2) HTTPS 经 CONNECT；3) HTTPS MITM（服务端生成 TLS 证书解析请求/响应并操作数据）；4) "Hijacked" 代理连接（handler 直接访问原始 net.Conn）。
- 可编程能力：
  - 按主机精确或正则匹配，仅对特定主机执行动作（如 DstHostIs、ReqHostMatches、UrlMatches）。
  - 在转发前/后操作请求与响应（reqHandlers、respHandlers、httpsHandlers 三类 handler）。
  - 自定义 `http.Transport` 执行目标请求；MITM 证书缓存复用以节省 CPU（生产建议启用）。
  - 相对路径目标重定向到自定义 handler；自定义 Logger 接口；`PreventCanonicalization` 关闭请求头规范化。
  - 错误处理：默认 500 带错误消息，可自定义 RespHandler（如脱敏 DNS 服务器地址）；`ConnectionErrHandler` 处理连接错误并可向客户端写原始数据。
- 生态与稳定性：创建 10 年、已成熟，生产可用；被 Stripe、Dependabot、go-git、Google、Grafana、Minikube、New Relic 等作为直接依赖。
- 示例完备：examples 目录覆盖常见用例；README 提供加头、条件拦截、CONNECT 拒绝等示例代码。

## 用法
- 最小示例：`proxy := goproxy.NewProxyHttpServer(); proxy.Verbose = true; log.Fatal(http.ListenAndServe(":8080", proxy))`。
- 请求拦截：`proxy.OnRequest().DoFunc(func(r *http.Request, ctx *goproxy.ProxyCtx)(*http.Request,*http.Response){...})`；返回非 nil response 则直接响应客户端。
- 条件处理：`proxy.OnRequest(goproxy.DstHostIs("www.reddit.com")).DoFunc(...)`；HTTPS 用 `HandleConnect(goproxy.AlwaysReject)` 在 CONNECT 阶段拒绝。
- 三种 handler 添加：`OnRequest(cond).HandleConnect(...)`、`OnRequest(cond).Do(...)`、`OnResponse(cond).Do(...)`。
- 客户端配置：浏览器设为 HTTP 代理（默认示例 localhost:8080），并信任代理 CA 证书（见 examples/customca/README.md）。
- 提交 PR 前跑 golangci-lint；欢迎提交案例研究。

## 限制
- 仅面向 Go 生态，无 Python/JS 等绑定；嵌入式使用需要 Go 工程能力。
- MITM 需要客户端信任代理 CA 证书，否则客户端报证书错误。
- 主机名大小写不敏感的匹配基于 DNS 行为；HTTPS CONNECT 阶段只能看到 Host/Port，路径级匹配需在 reqHandler 中做。
- 默认错误响应会回显错误消息，可能泄露内部信息，需自写 handler 脱敏。
- 流量规模定位为"合理规模"，非高性能网关级负载（对照 Envoy/Nginx 等专用网关）。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
