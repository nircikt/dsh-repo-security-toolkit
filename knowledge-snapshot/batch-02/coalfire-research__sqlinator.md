# coalfire-research/sqlinator

- 来源 URL: https://github.com/coalfire-research/sqlinator
- 采集方式: web_fetch https://raw.githubusercontent.com/coalfire-research/sqlinator/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: 用 mitmproxy 拦截全部 HTTP 流量，自动把 HTTP GET/POST 请求转发到 SQLMap 的 API 做 SQLi/XSS 测试。
- 用法要点: 仅支持 Python>=3.6，推荐 `pipenv install && pipenv shell`；1) 启动 SQLMap API：`python sqlmapapi.py -s`；2) `mitmdump -s "sqlinator.py <target domain>"`；3) 手动点击目标网站；4) 查看结果。
- 限制: 需手动浏览触发流量；依赖 mitmproxy 与 SQLMap API；README 极简。
- 验证状态: ok（README 抓取成功，HTTP 200）