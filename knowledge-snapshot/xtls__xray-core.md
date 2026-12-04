# 知识卡片：xtls/Xray-core

- 来源：https://raw.githubusercontent.com/xtls/Xray-core/main/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:30:00+08:00

## 能力
Project X 生态核心，提供 Xray-core 与 REALITY 等网络工具。Xray-core 是高性能代理内核，支持 VLESS/XTLS/REALITY/XUDP/PLUX 等协议。

## 用法要点
- 安装：Linux 官方脚本 `XTLS/Xray-install`、官方 Docker `ghcr.io/xtls/xray-core`、Homebrew `brew install xray`。
- 面板：3X-UI、Marzban、Hiddify、Xray-UI 等。
- 一键脚本：v2ray-agent、Xray_onekey 等。
- 编译（Windows PowerShell）：
  ```powershell
  $env:CGO_ENABLED=0
  go build -o xray.exe -trimpath -buildvcs=false -ldflags="-s -w -buildid=" -v ./main
  ```

## 限制
- 许可证 MPL-2.0。
- 可选组件 Wintun 以预编译签名二进制分发，遵循其自身许可。
- 项目列表收录要求：基于 Xray-core 构建核心体验、维护≥1 个月、≥30 stars、3 个月无活动移除。

## 验证
- README 原文已落盘（本文件）。
- 编译命令来自 README 官方示例，未在本机执行（shell 不可用）。