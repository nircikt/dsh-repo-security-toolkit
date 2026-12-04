# ebouther/opencode-unlimited-proxy

## 元数据
- **仓库**: ebouther/opencode-unlimited-proxy
- **区间**: batch-03b 第 106 个（105–125）
- **来源**: https://raw.githubusercontent.com/ebouther/opencode-unlimited-proxy/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:05+08:00（Asia/Singapore）
- **许可证**: 本仓库 MIT；引擎镜像 opencode2api 为 GPL-3.0；stack/warp 为第三方 MIT

## 能力
- 自托管、零成本的 OpenAI 兼容网关：把 OpenCode 免费层模型通过 OpenAI-compatible API 提供给 OpenCode CLI、9router、OmniRoute 等客户端，无需上游 API key、无花费。
- 完整复现免费层做门禁校验的客户端指纹（含易被忽略的 `read` 工具名与强制 `stream: true`），文档见 `docs/free-tier-gates.md`。
- 通过 N 个不同出口地址分摊每出口块的每日额度（IPv6 /64、IPv4 /32，UTC 00:00 重置），在 429/403 时自动轮换出口。
- Docker Compose 部署：`scripts/setup.sh` 环境向导（检测 IPv6 /64、写 .env、生成密钥与仪表盘口令）、`docker compose up -d`。
- 引擎 opencode2api：用户态 WireGuard 注册 Cloudflare WARP 出口，按出口块键控、429/403 轮换；提供 /v1/models、/v1/chat/completions、/healthz 仪表盘。
- 自备代理模式：`warp.enabled: false` + `proxies` 数组，可跳过 WARP，改用自有 HTTP/HTTPS 代理。
- 桥接模式（bridge）：Docker Desktop/macOS/Windows 可用，无 host 网络、无 TUN、无 IPv6 前缀。
- 验证工具：`scripts/gate-probe.py`（60 秒免安装验证上游门禁，带对照组）、`scripts/smoke.sh` 端到端冒烟、`scripts/proxy-pool.py` 代理测试与配置更新。
- 安全设计：默认仅绑定 127.0.0.1，API 匿名设计需自设 server_keys 与 webui 口令；CI 校验生成文件与脚本。

## 用法
- Linux（测试路径）：`./scripts/setup.sh --accept-tos --ipv6 auto --generate-keys && cd stack && docker compose up -d`；客户端配置 OpenAI-compatible 指向 `http://127.0.0.1:8080/v1`，key 用向导生成值。
- 免安装验证：`git clone` 后直接 `./scripts/gate-probe.py`；`./scripts/gate-probe.py --proxy http://127.0.0.1:18090` 指定代理。
- 自备代理：config.json 设 `warp.enabled: false`，`proxies` 填 http/https 代理，仅启动 `config-init opencode-engine`。
- macOS/Windows：`docker compose -f stack/docker-compose.bridge.yml up -d`（桥接模式，不轮换）。
- 调池：`warp.pool_size`（1–32）、`retry.max_attempts`；`/healthz` 查看 warp.active/standby。

## 限制
- 不消除上游配额：额度按出口块计量，上限 ≈ N × 单块配额，N 是可获得的独立出口块数量；WARP IPv4 出口是共享 NAT，常被耗尽，推荐路由 IPv6 /64。
- WARP 为共享消费网络：出口会重复、地理定位漂移、可能被拒或已耗尽；引擎会轮换但单请求可能重试多次。
- 免费层指纹不是公开契约，已多次变动，上游变更不保证兼容；无与 OpenCode/Cloudflare 的官方关联。
- WARP 模式依赖 Linux 宿主机网络模式、UDP 2408 出口；Docker Desktop 无法运行 WARP 模式，只能用桥接（不轮换）或远端代理。
- 上游契约风险：绕过免费层拒绝第三方调用本质是绕过门禁，README 明确提示自行判断合规性。
- `config-init` 每次 up 会重新播种卷内配置，仪表盘/手动改动可能被覆盖；引擎启动时才读配置。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
