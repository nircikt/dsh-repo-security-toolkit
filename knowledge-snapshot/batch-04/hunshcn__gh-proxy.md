# hunshcn/gh-proxy

- 来源: https://github.com/hunshcn/gh-proxy
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/hunshcn/gh-proxy/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:23+08:00
- 能力: GitHub release/archive/项目文件加速与 clone 代理，提供 Cloudflare Workers 无服务器版本与 Python(Flask) 版本。支持 raw.githubusercontent.com、release 文件、分支/commit 文件、gist raw 等输入；Python 版支持文件大小限制与特定 user/repo 封禁/白名单；私有仓库可经 `https://user:TOKEN@ghproxy.com/https://github.com/...` clone。
- 用法:
  - 使用: 在 GitHub URL 前加代理前缀（如 `https://gh.api.99988866.xyz/https://github.com/...`）或在站点输入框粘贴
  - CF Worker: 复制 index.js 到 Worker 代码框 Save and deploy；配置 ASSET_URL/PREFIX
  - Python Docker: `docker run -d --name="gh-proxy-py" -p 0.0.0.0:80:80 --restart=always hunsh/gh-proxy-py:latest`
  - Python 直接: `pip install flask requests` 后改 app/main.py 配置
- 限制: 演示站为公共服务，大规模使用须自行部署；CF Worker 免费版每天 10 万次请求/每分钟 1000 次（$5 档每月 1000 万次）；Python 版访问不了 github.io 时需改静态文件 URL。
- 验证: README 含简介、演示、两版差异、使用/部署、计费、changelog，内容完整。
- 验证状态: 文档/源码分析