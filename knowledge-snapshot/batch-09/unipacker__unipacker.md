# unipacker/unipacker

- 来源: https://github.com/unipacker/unipacker
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: 基于 Unicorn Engine 的跨平台 PE 自动脱壳工具。支持 ASPack/FSG/MEW/MPRESS/PEtite/UPX/YZPack 等；其它壳只要 API 实现也可，未知壳可手动指定起止地址或从 EP 模拟到 section hopping；产出可运行 Windows 二进制，无需 Windows 机器。
- 用法: 装 YARA，`pip3 install unipacker`，`unipacker` 进入交互（help 看命令）；开发 `pip3 install -e .`；Docker `docker run -it -v ~/local_samples:/root/unipacker/local_samples vfsrfs/unipacker`；第三方 REST 包装 restful4up。
- 限制: 依赖 Unicorn 已实现 API；面向 PE/Windows 样本；见项目许可。
- 验证: raw HEAD 200。