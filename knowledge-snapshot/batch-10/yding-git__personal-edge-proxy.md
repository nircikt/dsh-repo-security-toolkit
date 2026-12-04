# 知识卡片：yding-git/personal-edge-proxy

- 来源：https://raw.githubusercontent.com/yding-git/personal-edge-proxy/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:56:00+08:00

## 能力
personal-edge-proxy：作者实际使用并审计过的个人代理架构。Hysteria2 作日常主入口；AI 流量优先走独立 Cloudflare WARP 出口；需要更稳定的 Claude/Anthropic 出口时再接固定 SOCKS5；REALITY 与 Cloudflare Tunnel 仅作入口冗余。强调「REALITY/Tunnel 解决怎么进 VPS，WARP/SOCKS5 解决从哪里出去」。

## 用法要点
- 从零顺序：选 VPS（`docs/vps-selection.md`）→ 配 SSH 公钥 → 先部署最小 HY2 → 按需加 WARP/Fixed SOCKS5 → UDP 不稳再补 REALITY。
- 推荐档位 A–E：A 单 HY2；B +REALITY 备用；C +AI 走 WARP；D +Claude 固定 SOCKS5（作者最推荐）；E 再加 Tunnel 冗余。
- SSH 引导先由人完成（`ssh-keygen -t ed25519` + 上传公钥），再交 AI 施工。
- 现网配置经「现网验证 → 只读审计 → 官方文档复核 → 脱敏清理 → 公开 example」；仓库提供 `examples/` 三个可复制示例与 `docs/` 三篇文档。
- 端口布局示例：TCP 22 SSH、TCP 443 REALITY、UDP 24443 HY2。

## 限制
- README 附免责声明：用于个人远程访问、网络工程学习与开发测试，需遵守当地法律、VPS AUP 与目标服务条款，不要部署成无认证公共代理。
- 非规避 ToS 的保证方案，不保证账号不触发风控。
- 未在本机部署（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机部署（shell 不可用）。