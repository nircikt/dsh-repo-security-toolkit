# metacubex/mihomo

- 来源: https://github.com/MetaCubeX/mihomo
- 采集方式: raw HEAD README (HTTP 200)；api.github.com/repos/metacubex/mihomo 元数据核验（HTTP 200）
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 7. 反向代理 / API 中转 / 隧道

## 能力
注意：本仓库并非 Clash Meta 代理内核，而是 Mihomo API（星穹铁道）解析数据的 Python Pydantic 模型库——带类型提示与自动补全。API 地址 `https://api.mihomo.me/sr_info_parsed/{UID}?lang={LANG}`。提供 V1/V2 两套解析数据模型（`mihomo.models.v1.StarrailInfoParsedV1`、`mihomo.models.StarrailInfoParsed`）。配套工具：去重角色、合并角色数据、数据持久化（pickle/json）。API 元数据：36k+ stars，Python，topics: honkai-star-rail, mihomo, python, star-rail-api，MIT，主页 https://wiki.metacubex.one，2026-11-30 最近推送。

## 用法
- 安装: `pip install -U git+https://github.com/KT-Yeh/mihomo.git`
- 基本: `client.fetch_user_v1(800333171)` / `client.fetch_user(800333171, replace_icon_name_with_url=True)`
- 工具: `mihomo.tools.remove_duplicate_character(data)`、`tools.merge_character_data(new_data, old_data)`
- 持久化: pickle+zlib 压缩存/取，或 `data.json(by_alias=True, ensure_ascii=False)` + `StarrailInfoParsed.parse_raw(json_data)`

## 限制
- 仓库名为 mihomo 但实际是星穹铁道 API 客户端，与代理内核无直接关系；勿按 Clash Meta 核心预期使用。
- 依赖外部 api.mihomo.me 服务可用性。
- 仅 Python 客户端。

## 验证
状态: 文档/源码分析
说明: 仅采集 README + GitHub API 元数据核验（描述确认星穹铁道 API 模型），未安装/运行。许可证 MIT。