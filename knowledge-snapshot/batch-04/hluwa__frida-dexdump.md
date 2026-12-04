# hluwa/frida-dexdump

- 来源: https://github.com/hluwa/frida-dexdump
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/hluwa/frida-dexdump/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:22+08:00
- 能力: FRIDA-DEXDump —— 基于 Frida 的内存 dex 搜索与 dump 工具，支持安全工程师分析恶意样本（脱壳）。特性：支持模糊搜索破损头部 dex（deep search 模式）；兼容所有 Frida 支持的 Android 版本；一键安装、无需改系统。
- 用法:
  - 安装: `pip3 install frida-dexdump`
  - dump 前台应用: `frida-dexdump -FU`
  - spawn 指定应用: `frida-dexdump -U -f com.app.pkgname`
  - 选项: `-o OUTPUT` 输出目录、`-d/--deep-search` 深度搜索（推荐，更完整但更慢）、`--sleep SLEEP` 启动等待（spawn 默认 5s）
  - 开发: `make`；依赖见 requirements.txt
- 限制: 需 Frida 环境（设备已 root 或对应 frida-server）；deep search 耗时；对加固壳仅 dump 内存中的 dex。
- 验证: README 含特性、安装、CLI 用法与参数、截图、内部原理文章链接，自洽。
- 验证状态: 文档/源码分析