# 知识卡片：frida/frida

- 来源：https://api.github.com/repos/frida/frida/readme（base64 解码）
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:50:00+08:00

## 能力
动态插桩工具包，面向开发者、逆向工程师与安全研究者。可在运行时注入并 hook 进程。

## 用法要点
- 安装（推荐预编译二进制）：`pip install frida-tools`（CLI）、`pip install frida`（Python 绑定）、`npm install frida`（Node.js 绑定）。
- 也可从 Releases 下载预编译二进制，或 `make` 自行构建（`./configure` 可设 `--prefix` 等）。
- CLI 工具：`frida`、`frida-ls-devices`、`frida-ps`、`frida-kill`、`frida-trace`、`frida-discover` 等，需 `pip install colorama prompt-toolkit pygments websockets`。
- macOS：需 Xcode 开发者证书（`security find-identity -v -p codesigning`），导出 `MACOS_CERTID`/`IOS_CERTID`/`WATCHOS_CERTID`/`TVOS_CERTID` 后 `make`。
- 文档：https://frida.re/docs/home/。

## 限制
- 许可证未在 README 中明确标注（需查 LICENSE，通常为 MIT）。
- 仅提供注入与 hook 能力，具体用途合规自负。

## 验证
- README 原文已落盘（本文件）。
- 未在本机安装（shell 不可用）。