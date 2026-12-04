# 知识卡片：youssefnoser/magiskhluda

- 来源：https://raw.githubusercontent.com/youssefnoser/magiskhluda/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:56:00+08:00

## 能力
MagiskHluda（README 标题「Florida on Boot」）：Magisk 模块，基于 Florida（更不可检测的 Frida 分支），开机自动启动 Florida-server，面向安全测试与逆向的动态分析/反检测场景。新增 Web UI：启停服务器、命令用法文档、状态显示、自定义参数。支持 arm64 / arm / x86 / x86_64；每 12 小时检查更新。

## 用法要点
- 安装：从 Releases 下载对应架构 ZIP（或通用包），用 Magisk/KSU/KSUN/APatch 等 root 方案刷入。
- 排错见 troubleshooting.md。
- 源码构建：用 vcpkg 装 `rapidjson`、`restclient-cpp`，再在 CLion/Visual Studio 运行 `main.cpp`。

## 限制
- README 明确警告：停止 Florida 服务器可能导致系统 UI 崩溃（已知问题），停止前保存重要工作。
- 仍被检测时可考虑 ZygiskFrida 作为替代。
- 面向本人授权的 Android 安全测试/逆向。
- 未在本机刷入/运行（shell 不可用）。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机使用（shell 不可用）。