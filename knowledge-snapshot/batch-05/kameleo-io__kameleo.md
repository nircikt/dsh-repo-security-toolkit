# kameleo-io/kameleo

- 来源: https://github.com/kameleo-io/kameleo
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/kameleo-io/kameleo/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 自托管反检测浏览器，规模化浏览器自动化、避免被封，按并发浏览器数定价（无按请求计费）。
- 双引擎：Chroma（Chrome）与 Junglefox（Firefox），可同时运行以分散指纹；Chroma 内核在 Chrome 稳定版发布后 5 天内更新，Junglefox 每 2 个月更新。
- 指纹来自真实设备、持续更新；支持移动端浏览器 profile（Android Chrome / iOS Safari）。
- 持久化 profile 与会话预热、代理集成（HTTP/HTTPS/SOCKS5/SSH，自动匹配时区/地理位置）、无头模式、多内核、Docker 部署。
- 兼容 Selenium、Puppeteer、Playwright，提供 Python/JS/C# SDK。
- 有验证报告（Fingerprint.com、Reddit、Cloudflare、Google、Amazon 等站点的通过情况）。

## 用法
- 安装：Windows `winget install Kameleo.App`、macOS `brew install --cask kameleo`、Docker `docker pull kameleo/kameleo-app:latest`。
- SDK：`npm install @kameleo/local-api-client playwright`。
- 使用：`KameleoLocalApiClient({basePath:"http://localhost:5050"})` 创建 profile，`chromium.connectOverCDP(ws://localhost:5050/playwright/${profile.id})`。
- 免费层：2 个并发浏览器、每月 300 分钟、100 云 profile。

## 限制
- 商业产品（免费层可用），无头模式需 Business 及以上计划。
- 自托管，数据不离开自有服务器。
- 面向规模化自动化/抓取，README 含与 Multilogin/GoLogin/Camoufox 等对比。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
