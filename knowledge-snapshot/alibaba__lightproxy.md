# 知识卡片：alibaba/lightproxy

- 来源：https://api.github.com/repos/alibaba/lightproxy/readme（base64 解码）
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T08:10:00+08:00

## 能力
基于 whistle 的开源抓包调试代理，macOS/Windows 跨平台，一键安装证书与系统代理设置。Out-of-the-box 自动化，含证书安装与系统代理配置。

## 用法要点
- 下载：macOS `.dmg`、Windows `.exe`（gw.alipayobjects.com）。
- 快速开始：https://lightproxy.org/docs/getting-started。
- 开发：`git clone`、`yarn install-deps`、`yarn run dev`；Node >12（important）。
- 打包：`npm install -g electron-builder`。

## 限制
- 许可证未在 README 中明确标注（需查 LICENSE）。
- 仅 macOS/Windows，无 Linux 原生包。
- 基于 whistle，功能受 whistle 上游约束。

## 验证
- README 原文已落盘（本文件）。
- 未在本机安装（shell 不可用）。