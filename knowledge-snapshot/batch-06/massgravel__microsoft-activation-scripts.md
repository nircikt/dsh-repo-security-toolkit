# massgravel/microsoft-activation-scripts

- 来源: https://github.com/massgravel/Microsoft-Activation-Scripts
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 6. 破解 / Keygen / 授权 / 补丁

## 能力
开源 Windows / Office 激活器（MAS），含 HWID、Ohook、TSforge、Online KMS 四种激活方法及高级故障排查。可激活 Windows / Office / ESU。最新版本 3.14（2026-11-11）。

## 用法
- 方法1 PowerShell（Win 8.1/10/11）: `irm https://get.activated.win | iex`；被 ISP/DNS 阻断时 `iex (curl.exe -s --doh-url https://1.1.1.1/dns-query https://get.activated.win | Out-String)`；菜单选绿色选项编号
- 方法2 传统（Vista+）: 下载 `MAS_AIO.cmd`（或 MAS_AIO.zip）→ 运行 → 选绿色选项
- 主页 https://massgrave.dev/ ；故障排查 https://massgrave.dev/troubleshoot

## 限制
- 属激活绕过工具，使用需遵守微软许可与所在地法律。
- README 警告：第三方可能篡改 URL 分发伪装 MAS 的恶意软件，执行前核对 URL 与来源。
- 部分 ISP/DNS 屏蔽其域名，需 DoH。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未下载/运行脚本。