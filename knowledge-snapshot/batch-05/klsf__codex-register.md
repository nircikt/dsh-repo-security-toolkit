# klsf/codex-register

- 来源: https://github.com/klsf/codex-register
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/klsf/codex-register/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 自动注册 OpenAI 账号、读取邮箱验证码、生成 Codex OAuth 授权文件，支持批量处理指定邮箱列表。
- 支持邮箱 provider：cloudflare、gmail、hotmail。
- 支持多种运行模式：直接注册并授权（--sign）、只注册 ChatGPT 并保存 accessToken（--at）、在基础资料页前停止（--mode 1）、浏览器模式获取 Sentinel token（--st）。
- 支持 CLIProxyAPI 自动上传授权文件。

## 用法
- 环境：Node.js 20.18+、可用代理、一个邮箱 provider。
- 安装：`npm install`；复制 `config.example.json` 为 `config.json` 并修改。
- 运行：`npm run dev` / `npm run build && npm run start`；参数 `--n <次数>`、`--sign`、`--at`、`--mode 1`、`--st`。
- 批量：`npm run batch -- --emails a@example.com,b@example.com` 或 `--file emails.txt`。
- 授权文件保存到 `auth/`，格式 `日期-邮箱.json`。

## 限制
- README 声明仅供学习、研究与接口行为测试，使用者需自行确保符合目标平台条款与法规。
- 依赖代理与邮箱 provider 可用性，账号存在封禁/限制风险。
- 面向自动化注册场景。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
