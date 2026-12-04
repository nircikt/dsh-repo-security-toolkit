# 知识卡片：FlareSolverr/FlareSolverr

- 来源：https://api.github.com/repos/FlareSolverr/FlareSolverr/readme（base64 解码）
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T08:10:00+08:00

## 能力
代理服务器，绕过 Cloudflare 与 DDoS-GUARD 防护。用 Selenium + undetected-chromedriver 启动无头 Chrome，等待挑战解决后返回 HTML 与 cookies，供其他 HTTP 客户端复用。

## 用法要点
- Docker（推荐）：`docker run -d --name=flaresolverr -p 127.0.0.1:8191:8191 -e LOG_LEVEL=info --restart unless-stopped ghcr.io/flaresolverr/flaresolverr:latest`。
- 预编译二进制：仅 x64（Windows/Linux），Releases 下载。
- 源码：Python 3.11 + Chrome，`pip install -r requirements.txt`、`python src/flaresolverr.py`。
- API：`POST http://localhost:8191/v1`，body `{"cmd":"request.get","url":"...","maxTimeout":60000}`。
- 会话：`sessions.create`、`sessions.list`、`sessions.destroy`，保留 cookies 避免重复解题。
- 环境变量：LOG_LEVEL、LOG_FILE、LOG_HTML、PROXY_URL、CAPTCHA_SOLVER、TZ、LANG、HEADLESS、DISABLE_MEDIA、BROWSER_WAIT_TIMEOUT、TEST_URL、PORT、HOST、PROMETHEUS_ENABLED 等。

## 限制
- 许可证未在 README 中明确标注（需查 LICENSE，通常 MIT）。
- 内存消耗大（每请求新浏览器），低 RAM 机器勿高频请求；用 `--tmpfs /tmp:size=256M,mode=1777` 优化。
- 验证码求解器当前均不工作（README 明确警告）。
- 不要暴露到公网，可被滥用。
- 预编译与源码仅 x64。

## 验证
- README 原文已落盘（本文件）。
- 未在本机部署（shell 不可用）。