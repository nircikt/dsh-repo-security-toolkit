# polymorf/findcrypt-yara

- 来源: https://github.com/polymorf/findcrypt-yara
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/polymorf/findcrypt-yara/HEAD/README.md, HTTP 200)
- 采集时间: 2026-12-04T07:52+08:00
- 能力: IDA Pro 插件，用 YARA 规则在二进制中查找加密常量（crypto constants）及其它特征，辅助识别算法。支持用户自定义规则文件。
- 用法: 先装 `yara-python`（`pip install yara-python`，勿装 yara 包）；自定义规则放 `$HOME/.idapro/plugins/findcrypt-yara/*.rules`（Linux/macOS）或 `%APPDATA%\Roaming\Hex-Rays\IDA Pro\plugin\findcrypt-yara\*.rules`（Windows）。
- 限制: 需 IDA Pro 与 yara-python；规则质量决定检出效果；仅供授权分析。
- 验证: 文档/源码分析（仅采集 README，未安装）。