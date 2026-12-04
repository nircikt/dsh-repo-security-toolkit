# barnardb/cookies

- 来源 URL: https://github.com/barnardb/cookies
- 采集方式: web_fetch https://raw.githubusercontent.com/barnardb/cookies/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 从 Chrome/Chromium/Firefox/Safari 的 cookie 数据库提取 cookie；可取单个 cookie 值，或取某 URL 适用的全部 cookie 并输出为 HTTP Cookie 头格式；底层基于 zellyn/kooky，本工具提供 CLI（选择浏览器、按 URL 过滤）。
- 用法要点: macOS `brew install barnardb/cookies/cookies`；`cookies <URL>` 输出 Cookie 头格式；`cookies <URL> <cookie-name>` 取单值；`-b` 指定浏览器（可重复）、`-a` 缺失时不报错、`-vv` 详细；配合 curl `--cookie "$(cookies URL)"`；`go build` 构建（需 Go）。
- 限制: 读取 Safari cookie 有数据库权限问题（kooky #7）；需 Go 构建（除 macOS Homebrew）；本质是 kooky 的 CLI 封装。
- 验证状态: ok（README 抓取成功，HTTP 200）