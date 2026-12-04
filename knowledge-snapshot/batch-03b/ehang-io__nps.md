# ehang-io/nps

## 元数据
- **仓库**: ehang-io/nps
- **区间**: batch-03b 第 107 个（105–125）
- **来源**: https://raw.githubusercontent.com/ehang-io/nps/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:05+08:00（Asia/Singapore）
- **许可证**: 未在 README 声明

## 能力
- NPS 是轻量、高性能、功能强大的**内网穿透**代理服务器，带强大的 Web 管理终端。
- 协议支持全面：tcp、udp、http(s)、socks5、p2p、http proxy 等几乎所有常用协议。
- 全平台兼容（Linux、Windows、macOS、Synology 等），支持安装为系统服务。
- 双向控制：客户端与服务器端均可控制。
- HTTPS 集成：可将后端代理与 Web 服务转换为 HTTPS，支持多证书。
- Web UI 简单配置即可完成大部分需求；信息展示完整（流量、系统信息、实时带宽、客户端版本等）。
- 扩展功能丰富：缓存、压缩、加密、流量限制、带宽限制、端口复用等。
- 域名解析功能：自定义请求头、404 页配置、host 修改、站点保护、URL 路由、泛解析。
- 服务器端多用户与用户注册支持。

## 用法
- 下载对应系统版本（server 与 client 分离），releases 页获取。
- 服务器端：解压后执行安装命令——Linux/darwin 用 `sudo ./nps install`，Windows 管理员 cmd 执行 `nps.exe install`；默认端口 80/443（host 模式）、8080（Web 管理）、8024（网桥通信）。
- 启动：Linux/darwin `sudo nps start`，Windows `nps.exe start`；配置文件 Windows 位于 `C:\Program Files\nps`，Linux/darwin 位于 `/etc/nps`。
- 浏览器访问 `服务器IP:8080`，用默认用户名与口令登录（默认口令，正式使用必须修改），创建客户端。
- 客户端连接：在 Web 管理中复制启动命令执行（Linux 直接执行，Windows 将 ./npc 换为 npc.exe 用 cmd 执行）。
- 配置：客户端连接后在 Web 中配置穿透服务；高级用法见完整文档（ehang-io.github.io/nps）。

## 限制
- 默认管理口令为公开默认值，正式部署必须修改，否则管理面暴露风险高。
- 未在 README 声明许可证；文档以英文为主，中文文档在 README_zh.md。
- 功能扩展（缓存/压缩/加密等）需在 Web 中逐项配置，无开箱即用的自动化安装脚本说明。
- 无内置客户端自动升级机制；依赖系统服务安装，卸载/迁移需手工处理。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
