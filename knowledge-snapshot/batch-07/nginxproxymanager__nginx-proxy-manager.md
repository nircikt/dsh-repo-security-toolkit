# nginxproxymanager/nginx-proxy-manager

- 来源: https://github.com/NginxProxyManager/nginx-proxy-manager
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/nginxproxymanager/nginx-proxy-manager/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:48+08:00
- 能力: 预构建 Docker 镜像，提供可视化管理界面（Tabler）来做反向代理转发、重定向、stream、404 主机，自动 Let's Encrypt 免费 SSL 或自定义证书，访问列表/HTTP 基本认证、高级 Nginx 配置、用户管理与审计日志。无需懂 Nginx/Letsencrypt。
- 用法: 安装 Docker，写 docker-compose.yml（映射 80/81/443，挂载 ./data 与 ./etc/letsencrypt），`docker compose up -d`，浏览器访问 `http://127.0.0.1:81` 管理界面（默认账号 admin@example.com / changeme）。
- 限制: armv7 自 2.14+ 不再支持（需 2.13.7 标签）；面向家庭网络自托管反代；MIT。
- 验证: 文档/源码分析（仅采集 README，未部署）。