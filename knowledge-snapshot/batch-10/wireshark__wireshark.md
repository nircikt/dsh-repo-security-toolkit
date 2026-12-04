# 知识卡片：wireshark/wireshark

- 来源：https://raw.githubusercontent.com/wireshark/wireshark/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:48:00+08:00

## 能力
Wireshark 是跨平台网络流量分析器（sniffer），支持 Linux/macOS/Unix 及 Windows，GUI 用 Qt，抓包用 libpcap/npcap。附带命令行 TShark（类似 tcpdump/sun snoop）、editcap（读抓包文件、改写格式/删包）。支持多种抓包文件格式与压缩（GZIP/LZ4/ZSTD）。

## 用法要点
- 安装：Windows/macOS 官方包；Linux 各发行版标准/附加包；Homebrew/MacPorts 等第三方包。
- 抓包需要 dumpcap 提权（set-UID root）或访问 `/dev` 入口；不要直接把 Wireshark/TShark 设为 setuid。
- 命令行：`-n` 关闭所有名称解析，`-N mt` 关闭网络层地址解析；TShark 用 `tshark -v` 查构建信息。
- 抓包文件读取支持透明解压，可用 cmake `-DENABLE_ZLIB=OFF` 等关闭压缩。

## 限制
- 许可证 GNU GPLv2（含例外：部分工具如 pidl 为 GPLv3+，部分部分为其他兼容许可）。
- 无使用限制，但源码/二进制分发受 GPLv2 约束。
- 本项目未在本机安装/抓包（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机运行（shell 不可用）。