# 知识卡片：zeko2010ss/cursor-auto-free

- 来源：https://raw.githubusercontent.com/zeko2010ss/cursor-auto-free/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:56:00+08:00

## 能力
Cursor Auto Free（Node.js 版）：用 `puppeteer-real-browser` 做浏览器自动化，处理 cursor.com 完整注册流程、Cloudflare Turnstile 验证、邮箱验证，自动更新 Cursor 本地数据库的会话 token，并生成/应用新机器标识防跟踪。支持 TempMail.plus API 与 IMAP/POP3 邮箱。

## 用法要点
- 前置：Node.js v18+。安装：`npm install`。
- 配置 `.env`：`DOMAIN`、`TEMP_MAIL`/`TEMP_MAIL_EPIN`/`TEMP_MAIL_EXT`（设 `TEMP_MAIL=null` 走 IMAP/POP3）、`IMAP_SERVER/PORT/USER/PASS/DIR/PROTOCOL`、`BROWSER_HEADLESS`、`BROWSER_PATH`、`BROWSER_PROXY`。
- 运行：`node index.js`。

## 限制
- README 附教育用途声明：仅限教育/学习，禁止商用、盈利、转售或推广，作者不对滥用或违反第三方 ToS 负责，勿违反 Cursor AI 等平台服务条款。
- 依赖第三方邮箱与浏览器自动化，可用性受上游影响。
- 未在本机安装/运行（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机运行（shell 不可用）。