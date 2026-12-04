# ffay/lanproxy

## 元数据
- **仓库**: ffay/lanproxy
- **区间**: batch-03b 第 124 个（105–125）
- **来源**: https://raw.githubusercontent.com/ffay/lanproxy/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:09+08:00（Asia/Singapore）
- **许可证**: 未在 README 声明

## 能力
- **lanproxy**：把局域网个人电脑/服务器代理到公网的**内网穿透**工具，支持 TCP 流量转发，可承载任何 TCP 上层协议（访问内网网站、本地支付接口调试、SSH、远程桌面等）。
- 开源免费版：Java 实现（服务端 + Java 客户端），Web 在线配置管理（默认 8090 端口，admin/admin），支持 SSL（服务端 4993 / 普通 4900 端口），一个 server 支持多个客户端连接，配置数据存 `~/.lanproxy/config.json`。
- 多平台客户端：lanproxy-go-client 提供 mac/linux/windows 客户端二进制，免 Java 环境；支持普通端口与 SSL 端口两种连接方式。
- **个人升级版**（商业版，单独提供）核心功能：
  - 穿透基础功能同开源版，高性能，支持数万穿透连接。
  - 全新 UI，部署简单（Java + MySQL）。
  - 自定义域名绑定，穿透端口绑定域名。
  - 自定义域名 SSL 证书自动申请与续期。
  - 自定义客户端离线展示页面（可展示 HTML 单页）。
  - http/https/socks5 多模式客户端网络代理上网（在家访问公司网络）。
  - 多用户支持。
- 相关项目：lanproxy-go-client、http-proxy-server（配合家用公司网络）。
- 运营版已上线（nat.nioee.com）。

## 用法
- 获取发布包：源码 `mvn package`（产物在 distribution 目录，含 client 和 server），或直接下载 GitHub Releases。
- 服务端配置 conf/config.properties：`server.bind=0.0.0.0`、`server.port=4900`（与客户端通信）、SSL 配置（4993 端口 + jks + 口令）、Web 管理 `config.server.port=8090` 与 admin 口令。
- 浏览器打开 `http://ip:8090`，用配置的用户名口令登录，在 Web 界面创建客户端与代理配置。
- Java 客户端：conf/config.properties 配 client.key（与服务端创建客户端时一致）、server.host、server.port（ssl.enable=true 填 4993，否则 4900）；需 Java 1.7+；linux/mac 跑 `bin/startup.sh`，windows 跑 `bin/startup.bat`。
- Go 客户端（免 Java）：`./client_linux_amd64 -s SERVER_IP -p SERVER_PORT -k CLIENT_KEY`，SSL 加 `-ssl true`。
- 家用公司网络：配合 ffay/http-proxy-server 做 HTTP 代理（个人升级版已内置代理上网功能）。

## 限制
- 开源免费版仅支持 TCP 转发（无 UDP），80/443 端口复用与多用户、域名绑定/SSL 自动化等需购买个人升级版。
- Java 服务端 + MySQL（升级版）部署有一定门槛；开源版 Web 管理默认 admin/admin，公网暴露需改口令。
- 配置文件明文存 jks 口令与客户端 key，需自行保证文件安全。
- 未声明许可证；README 顶部大量商业版推广内容，开源版文档相对简略。
- 依赖第三方公网服务器（自备），数据流经该服务器，需自行评估安全边界。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
