# momenbasel/fastrecvsms

- 来源: https://github.com/momenbasel/FastRecvSMS
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 10. 批量注册 · 接码 / 临时邮箱

## 能力
面向安全专业人士的短信验证工具包。通过统一 CLI 购买临时手机号并接收短信验证码。多提供商：5sim.net 与 SMS-Activate 统一接口。实时监控（动画状态显示等待 SMS）、自动等待（一条命令买号并等码）、TOML 本地配置存 API Key（环境变量可覆盖）、丰富终端 UI、优雅中断（Ctrl+C 可取消或保留订单）。含 MCP Server，可让 AI 助手（Claude Code、Codex、Gemini、Cursor）自主买号收码。命令：balance / services / buy / check / cancel / finish / config。

## 用法
- 安装: `pip install fastrecvsms` 或 `pip install -e .`（Python 3.9+）
- 配置: `fastrecvsms config set-key 5sim YOUR_API_KEY`
- 使用: `fastrecvsms buy telegram --country russia`；`fastrecvsms buy whatsapp --country russia`；`--no-wait`、`--timeout 300`
- 别名: `frsms`；MCP: `pip install fastrecvsms[mcp]`，在 Claude Code/Cursor 配置 `fastrecvsms-mcp`
- 编程: `from fastrecvsms.config import Config; from fastrecvsms.providers import get_provider`

## 限制
- 依赖 5sim / SMS-Activate 付费接码服务，涉及成本与账号；仅供授权测试/研究。
- 需自行配置各提供商 API Key。
- SMS-Activate 国家用数字代码，未映射时用 `--country 187` 形式。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。许可证 MIT。