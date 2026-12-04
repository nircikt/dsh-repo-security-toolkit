# frida/frida

- 来源: https://github.com/frida/frida
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/frida/frida/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:18+08:00
- 能力: 动态插桩工具包（developer/逆向/安全研究）。跨平台，提供 CLI 工具（frida、frida-ps、frida-trace、frida-ls-devices、frida-kill、frida-discover）与 Python/Node 绑定，可注入脚本 hook 进程。
- 用法:
  - 预编译安装: `pip install frida-tools`（CLI）、`pip install frida`（Python）、`npm install frida`（Node）；或从 releases 下载二进制
  - 自建: `./configure` 后 `make`
  - CLI 依赖: `pip install colorama prompt-toolkit pygments websockets`
  - Apple 平台需受信任代码签名证书（security find-identity -v -p codesigning），导出 *_CERTID 后 make
- 限制: 需匹配目标架构/系统版本；Apple 平台需签名证书；文档外站 frida.re/docs。
- 验证: README 含两种安装方式、CLI 依赖、Apple 签名步骤与文档链接，简洁完整。
- 验证状态: 文档/源码分析