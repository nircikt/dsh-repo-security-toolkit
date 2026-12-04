# 知识卡片：xtls/xray-core

- 来源：https://raw.githubusercontent.com/xtls/xray-core/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:52:00+08:00

## 能力
Project X 生态核心，提供 Xray-core 与 REALITY 等网络工具。Xray-core 是高性能代理内核，支持 VLESS/XTLS/REALITY/XUDP/PLUX 等协议；源于 XTLS 协议，由 v2fly-core 分叉演进。配套官方 Docker、多平台 GUI 客户端（Windows/Android/iOS/macOS/Linux/OpenWrt 等）与面板（Remnawave、3X-UI、Marzban、Hiddify 等）。

## 用法要点
- 安装：Linux 官方脚本 XTLS/Xray-install；官方 Docker `ghcr.io/xtls/xray-core`；Homebrew `brew install xray`；一键脚本 v2ray-agent、Xray_onekey。
- 示例：VLESS-XTLS-uTLS-REALITY、VLESS-TCP-XTLS-Vision、XTLS/Xray-examples。
- 一键编译（Windows PowerShell）：
  ```powershell
  $env:CGO_ENABLED=0
  go build -o xray.exe -trimpath -buildvcs=false -ldflags="-s -w -buildid=" -v ./main
  ```
- 可复现发布：用固定 Go 版本并设 7 字节 commit id（见 README 各平台命令）。

## 限制
- 许可证 MPL-2.0。
- 可选组件 Wintun 以预编译签名二进制分发，遵循其自身许可（PBL）。
- 项目列表收录要求：基于 Xray-core 构建核心体验、维护≥1 个月、≥30 stars、3 个月无活动移除。
- 未在本机编译/部署（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 编译命令来自 README 官方示例，未在本机执行（shell 不可用）。