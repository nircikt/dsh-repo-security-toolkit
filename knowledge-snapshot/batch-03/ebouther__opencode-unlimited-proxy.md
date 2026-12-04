# ebouther/opencode-unlimited-proxy

## 元数据
- **仓库**: ebouther/opencode-unlimited-proxy
- **区间**: batch-03 第 106 个（84–125）
- **来源**: https://raw.githubusercontent.com/ebouther/opencode-unlimited-proxy/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: 本仓库文件 MIT；引擎镜像 `ghcr.io/jasonxu114514/opencode2api` 为 GPL-3.0；`stack/warp/` 为 MIT（alztrk）

## 能力
- 自托管、零成本的 OpenAI 兼容网关，面向 OpenCode 免费层（free tier），前置轮换出口地址；无上游 API key、无花费。
- 引擎 `opencode2api`（GPL-3.0）自建客户端身份/会话头，服务 `/v1/*`，运行用户态 WARP 池，遇 429/403 轮换出口。
- 复现免费层门控的完整客户端指纹（含两个易漏点：名为 `read` 的工具、强制 `stream: true`），见 `docs/free-tier-gates.md`。
- 按出口块（IPv6 /64、IPv4 /32，每日 00:00 UTC 重置）计量额度，可用额度 ≈ N × 每块配额，N 为可获得的独立块数；引擎按 429/403 轮换、失效即重注册。
- 默认模式：一个引擎进程 + 用户态 WARP 池；无特权容器、无 TUN、无外部 CONNECT 代理。
- 两种部署：
  - 默认引擎管理 WARP 池（Linux 原生，`network_mode: host`，出站 UDP 2408，建议路由 IPv6 /64）。
  - 传统外部池模式（特权容器 + TUN + tinyproxy + ofu-dedupe，Docker Desktop 不可用）。
  - Bridge 模式（macOS/Windows Docker Desktop，无 WARP，经自备 `proxies` 出站，不轮换）。
- 端口：OpenAI 兼容 API `127.0.0.1:8080/v1`，Web 面板 `127.0.0.1:8081`（admin/changeme-changeme，可改）。
- 验证工具：`scripts/gate-probe.py`（60 秒无安装探针，隔离每个上游门控并配对照）、`scripts/smoke.sh`（端到端）、`scripts/proxy-pool.py`（代理测试与配置更新）、单元测试 148 个（纯标准库）。
- 客户端接入：OpenCode CLI、9router（`oc2/<model>`，API type `chat`）、OmniRoute。

## 用法
```bash
git clone https://github.com/ebouther/opencode-unlimited-proxy.git
cd opencode-unlimited-proxy
./scripts/setup.sh --accept-tos --ipv6 auto --generate-keys
cd stack && docker compose up -d
```
验证：`./scripts/gate-probe.py`；`curl -s http://127.0.0.1:8080/v1/models -H "Authorization: Bearer local-test-key" | jq -r '.data[].id'`；`../scripts/smoke.sh`；`curl -s http://127.0.0.1:8080/healthz | jq .warp`。
自有代理：`warp.enabled: false`，填 `proxies`，`docker compose up -d config-init opencode-engine`。
Bridge（macOS/Windows）：`docker compose -f stack/docker-compose.bridge.yml up -d`。

## 限制
- 不消除上游配额：按出口块计量、每日重置，多出口 = 多块，但块可能被耗尽或被拒；不保证任何块有额度。
- WARP 是共享消费网络：出口会重复、地理位置异常、可能被拒；Cloudflare WARP 条款要求自行接受（`WARP_ACCEPT_TOS=1`），README 明确指出轮换出口绕过免费层门控可能违反 OpenCode 条款，由使用者自担。
- WARP 模式仅 Linux 原生（Docker Desktop 无 host 网络与 TUN）；macOS/Windows 只能 bridge 模式且不轮换。
- 默认监听绑定 127.0.0.1；`server_keys` 与面板口令默认值必须改，否则任何人可达即消耗额度。
- `config-init` 每次 `up` 重播种配置，本地改动会丢；模型清单是快照非契约，以 `/v1/models` 为准。
- 无上游变更担保；免费层指纹已变动过（约 2026-10-11、2026-10-13）。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未部署实测。
