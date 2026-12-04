# furax124/upx_compresser_and_patcher

- 来源: https://github.com/furax124/upx_compresser_and_patcher
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/furax124/upx_compresser_and_patcher/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:19+08:00
- 能力: Go 编写的工具，用 UPX 压缩 PE 文件并打补丁以阻止解压：校验 MZ 头、随机字符串替换节、patch UPX version block、替换 WinAPI 函数名、patch 32/64 位入口点、写回文件；可自动下载最新 UPX 压缩并 patch。兼容 Garble 混淆。
- 用法:
  - 要求 Go 1.23+ 与一个 PE 文件
  - 修改 main.go 中的 filepath，`go run main.go`
- 限制: 仅针对 PE；需自备/自动下载 UPX；改入口点/节存在兼容风险；仅供研究。
- 验证: README 含特性、要求、用法、Roadmap、前后对比截图与致谢，内容自洽。
- 验证状态: 文档/源码分析