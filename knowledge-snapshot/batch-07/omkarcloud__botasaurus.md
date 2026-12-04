# omkarcloud/botasaurus

- 来源: https://github.com/omkarcloud/botasaurus
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/omkarcloud/botasaurus/HEAD/README.md, HTTP 200；README 超长被截断，另存 spill 文件)
- 采集时间: 2026-12-04T07:50+08:00
- 能力: 一体化反检测爬虫框架。三个装饰器 `@browser`（humane 浏览器，真人鼠标轨迹、过 Cloudflare WAF/Turnstile/Datadome/Fingerprint 等）、`@request`（类浏览器 humane HTTP 请求，省代理成本）、`@task`（跑第三方库或任意 Python 任务并自动生成 UI/API）。含并行、缓存、代理、sitemap/links 过滤、profiles、扩展、把爬虫打包成桌面 App（Win/Mac/Linux）或 Web 站点、K8s 扩展、Docker/Gitpod/VM 部署。
- 用法: `python -m pip install --upgrade botasaurus`；`@browser def task(driver,data): driver.get(...); return {...}` 后调用即输出 JSON；`driver.google_get(url, bypass_cloudflare=True)` 过 Cloudflare JS+验证码挑战；`enable_human_mode()`；UI 模板用 botasaurus-starter（`python run.py`，localhost:3000）。
- 限制: 反检测爬取违反目标站 ToS，仅供研究；被检测多因数据中心 IP/headless/无 human mode；部分能力（desktop/server）需额外包。
- 验证: 文档/源码分析（仅采集 README，未运行）。