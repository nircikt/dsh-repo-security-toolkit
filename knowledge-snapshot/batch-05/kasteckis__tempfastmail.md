# kasteckis/tempfastmail

- 来源: https://github.com/kasteckis/tempfastmail
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/kasteckis/tempfastmail/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 自托管的临时快速邮箱服务，接收并展示邮件（首个自托管、一次性快速邮箱收件箱）。
- 提供在线 Demo（TempFastMail.com）。
- 邮件仅存储 48 小时，超时自动删除，支持管理界面手动删除，保护隐私。

## 用法
- Docker Compose：创建 `docker-compose.yml`，使用 `kasteckis/tempfastmail:latest`，配置 `CREATE_RECEIVED_EMAIL_API_AUTHORIZATION_KEY` 与 `DEFAULT_URI`，映射 80 端口与 sqlite 卷。
- 配置 CloudFlare Email Worker（免费）将收到的邮件发布到实例（见 CLOUDFLARE_EMAIL_WORKER_SETUP.md）。
- 访问网站即可收信。
- 生产镜像：`docker build --target frankenphp_prod -t kasteckis/tempfastmail:latest .`。

## 限制
- 依赖 CloudFlare Email Worker 转发邮件。
- 邮件 48 小时自动删除，不适合长期存储。
- 需自备域名与邮件接收链路。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
