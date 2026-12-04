# 知识卡片：zhoros/nortixmail

- 来源：https://raw.githubusercontent.com/zhoros/nortixmail/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:58:00+08:00

## 能力
Nortix Mail：自建一次性/可弃邮箱服务器（"像运行自己的 Gmail 服务器"），用于需要邮箱验证的注册，增强隐私、减少垃圾邮件。TLS 可选、可自动检测域名、迁移只需复制 `data` 目录。Node.js 实现，提供前端。

## 用法要点
- 无 Docker：`npm install` → `cd front` → `npm install` → `npm run build` → `cd ..` → `node main.js`；HTTP 服务监听 80 端口，需保证 25 端口可达以接收邮件。
- Docker：`git clone` → `docker compose up -d`；默认映射 `25:25`，用反向代理时建议不改（部分代理无法转发 SMTP）。
- 配置：编辑 `data/config.json` 改刷新间隔与每页邮件数。
- TLS：把证书与私钥（.crt/.key）放入 `data` 目录，文件名/扩展名无所谓，自动识别。

## 限制
- README 未显式写许可证（以仓库 LICENSE 为准）；当前不接受 PR，仅接受 issue。
- 不使用 TLS 时邮件传输为明文（SMTP 协议默认不要求 TLS），建议配置 TLS。
- 未在本机部署（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机部署（shell 不可用）。