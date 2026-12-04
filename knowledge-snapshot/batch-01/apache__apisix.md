# apache/apisix

- 来源 URL: https://github.com/apache/apisix
- 采集方式: web_fetch https://raw.githubusercontent.com/apache/apisix/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: Apache APISIX 动态、实时、高性能 API 网关（NGINX + etcd），亦可作 AI Gateway。流量管理：负载均衡、动态上游、金丝雀/蓝绿、熔断、认证鉴权、可观测性；多协议（TCP/UDP、Dubbo、MQTT、gRPC/gRPC-Web/转码、WebSocket、HTTP/3 QUIC、SSL 动态加载）；全动态热更新与热插件；细粒度路由（全/前缀匹配、Nginx 变量条件、多操作符、IPv6、TTL、优先级、GraphQL 过滤）；安全（key-auth/JWT/basic-auth/wolf-rbac/casbin/keycloak/casdoor、IP/Referer 黑白名单、IdP/OIDC、limit-req/count/conn、Anti-ReDoS、CORS、URI Blocker、Request Validator、CSRF）；OPS（Zipkin/SkyWalking、Consul/Nacos/Eureka/Zookeeper 服务发现、Prometheus、集群、Dashboard、REST Admin API、多日志器、Vault）；多语言插件（Java/Go/Python/Node RPC、Wasm）；Serverless（Lua/AWS Lambda/Azure/OpenWhisk）。单核 QPS 18k、8 核 140k。
- 用法要点: 一键 `curl -sL https://run.api7.ai/apisix/quickstart | sh`（9080 网关 + etcd）；Admin API 9180 建路由 `curl -i http://127.0.0.1:9180/apisix/admin/routes/1 -X PUT -d '{...}'`；`curl http://127.0.0.1:9080/get` 验证；插件开发见 docs；K8s 用 apisix-ingress-controller。
- 限制: 依赖 etcd；Admin API 默认仅 127.0.0.1；企业级特性需配置；Apache 2.0 License。
- 验证状态: ok（README 完整抓取）