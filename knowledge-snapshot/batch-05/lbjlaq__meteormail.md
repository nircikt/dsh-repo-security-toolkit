# lbjlaq/meteormail

- 来源: https://github.com/lbjlaq/meteormail
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/lbjlaq/meteormail/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 基于 Node.js 的自托管临时邮箱服务：即时创建、即用即走的一次性邮箱，用于接收验证码、保护隐私。
- Web 前端（自动分配临时邮箱 ID、刷新 ID、自定义 ID、复制地址、手动删除邮件）+ SMTP 服务（默认 25 端口）+ Socket.IO 实时接收。
- REST API：`GET /api/mails/:mailboxAddr`（列表）、`GET /api/mails/:mailboxAddr/:idx`（详情）、`DELETE /api/mails/:mailboxAddr/:idx`（删除）。
- 管理后台（登录保护）：动态设置邮件保留时效/数量、禁用邮箱前缀、中英文切换、深色模式。
- 配置优先级：.env > config.json。
- Docker 支持（docker-compose/手动构建/一键运行，官方镜像 lbjlaq/meteormail，ARM64+AMD64）。
- 域名接入：A 记录或 CNAME 均可自动作为邮箱后缀。

## 用法
- 环境：Node.js 16+，25 端口可用（可能需 root/authbind/setcap）。
- 直接安装：`git clone` → `npm install` → `npm start`。
- Docker：`docker run -d --name meteormail --restart=unless-stopped -p 80:80 -p 25:25 lbjlaq/meteormail:latest`。
- 测试：`swaks --to <id>@localhost --server 127.0.0.1:25 ...` 或 telnet SMTP 会话。
- 管理：访问 `/login.html`（默认 admin/admin，务必修改）。

## 限制
- 许可证未在 README 明确标注。
- 依赖 25 端口入站（公网 SMTP），可能被滥用，README 建议防火墙限制与仅指定域名访问。
- 邮件自动过期（默认 10 分钟/50 封可配），仅适合验证码接收场景。
- 基于 forsaken-mail 启发实现。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
