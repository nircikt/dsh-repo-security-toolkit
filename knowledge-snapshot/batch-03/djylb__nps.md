# djylb/nps

## 元数据
- **仓库**: djylb/nps
- **区间**: batch-03 第 99 个（84–125）
- **来源**: https://raw.githubusercontent.com/djylb/nps/HEAD/README.md （HTTP 200，raw HEAD README 一次成功；有中文文档 README_zh.md）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: 未在 README 声明（NPS Enhanced，基于 ehang-io/nps）

## 能力
- NPS Enhanced：轻量高效的 NAT 穿越与反向代理系统，带 Web 管理界面；基于 ehang-io/nps 的活跃维护增强版。
- 多协议支持：TCP/UDP 转发、HTTP/HTTPS 反向代理、HTTP/SOCKS5 代理、P2P 模式、Proxy Protocol、HTTP/3 等。
- 跨平台：Linux、Windows 为主（含 Windows 7 old 版本），可安装为系统服务；Android（djylb/npsclient）、OpenWrt（djylb/nps-openwrt）客户端。
- Web 管理界面：实时监控流量、连接状态、客户端状态。
- 安全与扩展：加密传输、流量限制、访问过期控制、证书管理与自动续期。
- 连接协议：TLS、QUIC、WSS 等客户端连接服务器方式。
- 部署：Docker（DockerHub `duan2001/nps`/`duan2001/npc`、GHCR）、Linux 安装脚本（`install.sh`、`nps install/start/update`）、Windows（`nps.exe install` 等）。
- 文档站：https://d-jy.net/docs/nps/；Telegram 群 t.me/npsdev；镜像 djylb/nps-mirror。
- 提示：需要获取真实客户端 IP 可配合 mmproxy（djylb/mmproxy-docker）。

## 用法
```bash
# Docker 服务端
docker pull duan2001/nps
docker run -d --restart=always --name nps --net=host -v $(pwd)/conf:/conf -v /etc/localtime:/etc/localtime:ro duan2001/nps
# Docker 客户端
docker pull duan2001/npc
docker run -d --restart=always --name npc --net=host duan2001/npc -launch="npc://YOUR_VKEY@203.0.113.10:8024?type=tls"
```
```bash
# Linux 服务端
wget -qO- https://raw.githubusercontent.com/djylb/nps/refs/heads/master/install.sh | sudo sh -s nps
sudo nps install && sudo nps start|stop|restart|uninstall
sudo nps update
```
```powershell
# Windows
.\nps.exe install
.\nps.exe start|stop|restart|uninstall
.\nps.exe update
```
配置：编辑 `/etc/nps/conf/nps.conf`（Linux）或安装目录 nps.conf（Windows）后启动；客户端启动命令从 Web UI 客户端页复制。

## 限制
- 基于 ehang-io/nps 的 fork/增强版，与上游 API 大体兼容但以本仓库文档为准。
- 默认管理端口 8080、桥接端口 8024，暴露公网需自行加防火墙/认证。
- Windows 7 需使用 old 版本并先装 SP1 与根证书。
- 证书自动续期、流量限制等功能依赖配置，无内置商业支持。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未部署实测。
