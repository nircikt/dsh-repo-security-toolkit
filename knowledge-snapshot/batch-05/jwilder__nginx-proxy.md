# jwilder/nginx-proxy

- 来源: https://github.com/jwilder/nginx-proxy
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/jwilder/nginx-proxy/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 自动反向代理：容器内运行 nginx 与 docker-gen，docker-gen 在容器启停时生成并重载 nginx 反代配置。
- 基于 `VIRTUAL_HOST` 环境变量自动为容器做子域名路由。
- 提供 Debian 基础、Alpine（`-alpine`）、dockergen 分离部署三种镜像变体。

## 用法
- 运行：`docker run --detach --name nginx-proxy --publish 80:80 --volume /var/run/docker.sock:/tmp/docker.sock:ro nginxproxy/nginx-proxy:1.11`。
- 被代理容器需暴露端口并设置 `VIRTUAL_HOST=foo.bar.com`，DNS 解析到代理主机。
- 镜像拉取：`nginxproxy/nginx-proxy:1.11`、`:1.11-alpine`、`:1.11-dockergen`。

## 限制
- 面向 Docker 环境的自动反代，需挂载 docker.sock。
- README 建议生产环境避免使用 `latest`/`alpine`/`dockergen` 浮动标签，应指定明确版本。
- 由 ZeroSSL 官方维护，配套 SSL/TLS 方案。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
