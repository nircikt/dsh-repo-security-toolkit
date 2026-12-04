# 知识卡片：virb3/magisk-frida

- 来源：https://raw.githubusercontent.com/virb3/magisk-frida/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:25:00+08:00

## 能力
MagiskFrida：开机自动运行 frida-server 的 Magisk 模块，支持多种 root 方案（Magisk / KernelSU / APatch）。支持架构 arm64 / arm / x86 / x86_64。模块挂接官方 Frida 构建流程，frida-server 版本更新即时同步。

## 用法要点
- 安装：从 releases 下载 `MagiskFrida.zip` 刷入（不要用已废弃的 Magisk 模块仓库版本）。
- 默认监听 `127.0.0.1:27042`；改端口：`echo 41337 > /data/adb/modules/magisk-frida/port` 后重启。
- 自行构建：`uv sync` → `uv run python3 main.py`；产物 ZIP 在 `/build`，frida-server 下载在 `/downloads`。
- 排错见 TROUBLESHOOTING.md。

## 限制
- 需已 root 的 Android 设备与对应 root 方案。
- 监听默认仅本机回环，远程使用需自行转发/改端口。
- 仅用于本人授权的测试设备。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机安装/刷入（shell 不可用）。