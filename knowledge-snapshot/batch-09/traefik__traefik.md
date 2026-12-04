# traefik/traefik

- 来源: https://github.com/traefik/traefik
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: 现代 HTTP 反向代理与负载均衡器（Go 单二进制），面向微服务。自动监听编排/注册中心（Docker/Swarm/K8s/Consul/Etcd/Rancher/ECS）动态生成路由、无需重启；多负载算法、Let's Encrypt 自动 HTTPS（通配证书）、熔断/重试、Web UI、WebSocket/HTTP2/gRPC、指标（Prometheus/Datadog/Statsd/InfluxDB）、访问日志、REST API、Docker 镜像。
- 用法: 下 release 或 `docker run -d -p 8080:8080 -p 80:80 -v $PWD/traefik.toml:/etc/traefik/traefik.toml traefik`；`./traefik --configFile=traefik.toml`；5 分钟 quickstart 见 doc.traefik.io。
- 限制: MIT；大版本迁移需看 migration guide；企业支持商业。
- 验证: raw HEAD 200，含 overview/features/backends/quickstart/docs。