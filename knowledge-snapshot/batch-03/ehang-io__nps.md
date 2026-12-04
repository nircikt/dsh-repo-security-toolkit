# ehang-io/nps

## 元数据
- **仓库**: ehang-io/nps
- **区间**: batch-03 第 107 个（84–125）
- **来源**: https://raw.githubusercontent.com/ehang-io/nps/HEAD/README.md （HTTP 200，raw HEAD README 一次成功；有中文文档 README_zh.md）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: 未在 README 声明（GPL 类，需查仓库 LICENSE）

## 能力
- NPS：轻量、高性能、强大的**内网穿透**代理服务器，带强大 Web 管理终端。
- 协议支持全面：tcp、udp、http(s)、socks5、p2p、http proxy 等几乎全部常用协议。
- 平台兼容：linux、windows、macos、Synology 等，可简单安装为系统服务。
- 控制：客户端与服务端均可控制。
- HTTPS 集成：把后端代理与 Web 服务转换为 https，支持多证书。
- Web UI 简单配置即可完成大部分需求；完整信息展示：流量、系统信息、实时带宽、客户端版本等。
- 扩展功能：缓存、压缩、加密、流量限制、带宽限制、端口复用等。
- 域名解析：自定义 header、404 页面配置、host 修改、站点保护、URL 路由、泛解析。
- 服务端支持多用户与用户注册。
- 默认端口：80、443（host 模式默认）、8080（Web 管理）、8024（网桥，服务端与客户端通信）。

## 用法
```bash
# 下载对应系统版本（服务端与客户端分离），releases 见 https://github.com/ehang-io/nps/releases
# Linux/darwin
sudo ./nps install
sudo nps start
# Windows（管理员 cmd）
nps.exe install
nps.exe start
```
- 配置路径：Windows `C:\Program Files\nps`，Linux/darwin `/etc/nps`。
- 启动后访问 `server IP:8080`，默认账号 `admin/123`（正式使用必须修改）。
- 创建客户端，从 Web 管理界面复制启动命令，客户端执行（Linux 直接执行，Windows 用 npc.exe）。
- 需要注册系统服务见文档。
- 客户端连接后在 Web 配置对应穿透服务；高级用法见完整文档 https://ehang-io.github.io/nps/。

## 限制
- 默认管理口令 admin/123，公网部署必须修改并加防火墙。
- 默认开放 80/443/8080/8024，暴露面需自行收敛。
- 上游 fork 项目众多（如 djylb/nps Enhanced），功能演进以各 fork 为准；本仓库（原版）维护节奏需关注。
- 无内置认证加密之外的安全审计；p2p 模式受 NAT 设备类型限制。
- 未在 README 声明许可证，商用前需确认。

## 验证状态
- **文档/源码分析**：README 完整采集（HTTP 200），未部署实测。
