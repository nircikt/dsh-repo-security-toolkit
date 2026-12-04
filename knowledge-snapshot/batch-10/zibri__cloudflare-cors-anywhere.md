# 知识卡片：zibri/cloudflare-cors-anywhere

- 来源：https://raw.githubusercontent.com/zibri/cloudflare-cors-anywhere/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:58:00+08:00

## 能力
cloudflare-cors-anywhere：跑在 Cloudflare Worker 上的 CORS 代理。可绕过浏览器 CORS 限制，转发任意请求；支持发送/读取禁止头（通过 `x-cors-headers` 请求头与 `cors-received-headers` 响应头）。

## 用法要点
- 部署：用 Wrangler CLI，`npx wrangler deploy`；或点 Deploy to Workers 按钮。
- 用法：`fetch('https://<worker>/?<目标URL>', {method, headers:{'x-cors-headers': JSON.stringify({...})}})`；所有收到的头也在 `cors-received-headers` 中返回。
- 自建很简单：注册 Cloudflare 账号并上传 worker 代码。

## 限制
- README 未显式写许可证（以仓库 LICENSE 为准）。
- Demo 站点禁止滥用（仅测试），只接受 fetch 与 xmlhttprequest，滥用会被封。
- 面向本人授权的跨域访问测试。
- 未在本机部署（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机部署（shell 不可用）。