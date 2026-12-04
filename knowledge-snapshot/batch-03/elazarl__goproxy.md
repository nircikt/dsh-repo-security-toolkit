# elazarl/goproxy

## 元数据
- **仓库**: elazarl/goproxy
- **区间**: batch-03 第 109 个（84–125）
- **来源**: https://raw.githubusercontent.com/elazarl/goproxy/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: BSD-3-Clause

## 能力
- GoProxy：用 Go（Golang）创建**可定制** HTTP/HTTPS 代理服务器的库，多个可配置项；目标提供优化、可编程的代理，适合合理流量规模。
- 代理本体就是 `net/http` handler，可叠加多个中间件（panic recover、日志、压缩等），易与其他 HTTP 网络库集成。
- 特性：仅对特定 host 执行动作（等值比较或正则）；在发往浏览器前操纵请求与响应；使用自定义 `http.Transport` 访问目标；可指定 MITM 证书缓存（复用同主机证书省 CPU，生产建议启用）；对相对路径目标重定向到自定义 handler；可自选日志器（实现 `Logger` 接口）；可禁用 HTTP 头规范化（`PreventCanonicalization`）。
- 代理模式：1) 常规 HTTP 代理；2) HTTPS 经 CONNECT；3) HTTPS MITM（自生成 TLS 证书解析请求/响应并处理）；4) "Hijacked" 代理连接（handler 访问原始 net.Conn 数据）。
- 请求/响应操纵三类 handler：`httpsHandlers`（CONNECT 后、连目标前）、`reqHandlers`（发往目标前）、`respHandlers`（收到响应后、回传客户端前）；提供 `OnRequest(...).Do/DoFunc`、`OnResponse(...).Do`、`HandleConnect` 等便捷方法，条件如 `DstHostIs`、`ReqHostMatches`、`UrlMatches`、`AlwaysReject`。
- 错误处理：默认 500 带错误信息，可自定义 RespHandler 改写（如脱敏 DNS 错误服务器地址）；连接错误经 `proxy.ConnectionErrHandler`（可访问原始连接写回数据，之后连接自动关闭）。
- 成熟度：创建 10 年，已达生产成熟，Stripe、Dependabot、go-git、Google、Grafana、Minikube、New Relic 等直接依赖。

## 用法
```go
package main

import (
    "log"
    "net/http"
    "github.com/elazarl/goproxy"
)

func main() {
    proxy := goproxy.NewProxyHttpServer()
    proxy.Verbose = true
    log.Fatal(http.ListenAndServe(":8080", proxy))
}
```
加请求头：
```go
proxy.OnRequest().DoFunc(func(r *http.Request, ctx *goproxy.ProxyCtx) (*http.Request, *http.Response) {
    r.Header.Set("X-GoProxy", "yxorPoG-X")
    return r, nil
})
```
条件处理（如限时阻断某站）：
```go
proxy.OnRequest(goproxy.DstHostIs("www.reddit.com")).DoFunc(func(req *http.Request, ctx *goproxy.ProxyCtx) (*http.Request, *http.Response) {
    if h, _, _ := time.Now().Clock(); h >= 8 && h <= 17 {
        return req, goproxy.NewResponse(req, goproxy.ContentTypeText, http.StatusForbidden, "Don't waste your time!")
    }
    return req, nil
})
```
客户端需信任代理 CA 证书；示例默认代理地址 `localhost:8080`；更多见 `examples` 目录。

## 限制
- 是**库**而非现成代理服务，需自己写主程序/集成；无内置 Web UI。
- MITM 模式需客户端信任其 CA；证书缓存默认关闭，生产应启用。
- CONNECT 阶段只有 URL.Hostname/Port，按路径匹配需在 `Do` 阶段处理（README 明确警示）。
- 无 TLS 终止之外的安全审计；面向开发集成，非开箱即用的企业代理。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未编写代码或运行实测。
