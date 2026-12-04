# proxifly/free-proxy-list

- 来源: https://github.com/proxifly/free-proxy-list
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:17+08:00
- 能力: 每 5 分钟抓取并校验全球免费代理（HTTP/HTTPS/SOCKS4/SOCKS5），按协议/国家分类，提供 .json/.txt/.csv/.yaml 多格式；官方 NPM 模块 proxifly 可编程获取；覆盖 142 国、约 1.2 万代理。
- 用法: cURL 直接拉取 `https://cdn.jsdelivr.net/gh/proxifly/free-proxy-list@main/proxies/all/data.txt`；或 `npm install proxifly` 后 `new Proxifly({apiKey}).getProxy({protocol,country,...})`。
- 限制: 免费代理可用性不稳定；README 要求遵守 GitHub 可接受使用政策；apiKey 可选（去除限额）。
- 验证: HTTP 200，README 徽章显示 Updated Every 5 Minutes / all-12446。