# 知识卡片：wuchangming/spy-debugger

- 来源：https://raw.githubusercontent.com/wuchangming/spy-debugger/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:48:00+08:00

## 能力
spy-debugger：一站式页面调试 + 抓包工具。可远程调试任何手机浏览器页面、任何手机移动端 WebView（微信、HybridApp 等），支持 HTTP/HTTPS，无需 USB 连接。内部集成 weinre、node-mitmproxy、AnyProxy；自动忽略原生 App 发起的 HTTPS 请求，只拦截 WebView 发起的 HTTPS，对使用 SSL pinning 的原生 App 无影响。

## 用法要点
- 安装：Windows `npm install spy-debugger -g`；Mac `sudo npm install spy-debugger -g`。
- 上手：手机与 PC 同一 Wi-Fi → 命令行运行 `spy-debugger` → 手机设 HTTP 代理为 PC IP、端口默认 9888 → 手机先设代理再通过非微信浏览器访问 `http://s.xxx` 安装证书 → 访问待调试页面。
- 常用选项：`-p` 改端口；`-e http://127.0.0.1:8888` 设外部代理（配合 Charles/Fiddler）；`-w true` 页面内容可编辑；`-i true` 监控 iframe；`-b true` 只拦截浏览器发起的 HTTPS；`-c true` 允许 HTTP 缓存。
- 原理：拦截所有 HTML 请求注入 weinre 所需 js，免去逐页加代码。

## 限制
- iOS 15 调整代理协议后无法检测请求是否浏览器发起（`-b` 判断失效）。
- UC 浏览器等 userAgent 异常的浏览器可能误判，需 `-b false`。
- 首次需安装证书，iOS 新证书需手动开启信任。
- 仅用于本人授权的移动端页面调试。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机安装/运行（shell 不可用）。