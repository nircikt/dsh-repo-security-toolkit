# 知识卡片：xewdy444/cf-clearance-scraper

- 来源：https://raw.githubusercontent.com/xewdy444/cf-clearance-scraper/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:52:00+08:00

## 能力
CF-Clearance-Scraper：从对访客下发 Cloudflare 挑战的站点抓取 cf_clearance cookie 的简单程序，覆盖所有 Cloudflare 挑战类型（JavaScript、managed、interactive）。通过无头浏览器解挑战后提取 clearance cookie，并输出 JSON、cURL、wget、aria2 命令。

## 用法要点
- 安装：安装 Google Chrome；`pip install -r requirements.txt`。
- 运行：`python main.py [-f cookies.json] [-t TIMEOUT] [-p PROXY] [-ua USER_AGENT] [--disable-http2] [--disable-http3] [--headed] [-ac] [-c] [-w] [-a] URL`。
- 关键选项：`-f` 写 cookie JSON；`-t` 挑战求解超时；`-p` 代理；`-ua` 用户代理；`-ac` 取全部 cookie；`-c/-w/-a` 生成 cURL/wget/aria2 命令。
- 注意：用 clearance cookie 绕过时，取 cookie 的 user-agent 与 IP 必须与后续使用请求一致。

## 限制
- README 未列明确许可证（以仓库 LICENSE 为准）。
- 依赖本地 Chrome 与 Python 依赖；挑战类型/风控可能变化。
- 仅用于本人授权的站点访问测试。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机安装/运行（shell 不可用）。