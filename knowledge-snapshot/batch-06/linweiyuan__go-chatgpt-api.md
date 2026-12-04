# linweiyuan/go-chatgpt-api

- 来源: https://github.com/linweiyuan/go-chatgpt-api
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 分类: 7. 反向代理 / API 中转 / 隧道

## 能力
Go 编写的程序，尝试绕过 Cloudflare 使用 ChatGPT 接口。支持登录返回 accessToken、模型/插件查询、GPT-3.5/GPT-4 对话增删改查及分享、playground 登录返回 apiKey、apiKey 余额查询等。提供 `/imitate/v1/chat/completions` 接口，用 accessToken 模拟 apiKey，实现 ChatGPT 转 API（伪免费），可接入仅支持 apiKey 的第三方客户端。支持 `PROXY` 环境变量代理、`CONTINUE_SIGNAL=1` 自动继续会话、warp 配合、Render 一键部署。

## 用法
- Docker: `image: linweiyuan/go-chatgpt-api`，端口 8080
- 代理: `PROXY=http://127.0.0.1:20171` 或 `socks5://...`
- 第三方客户端集成: 设置 `CHATGPT_BASE_URL` / `API_REVERSE_PROXY` / `BASE_URL` 等指向本服务
- OpenAI SDK 兼容: `openai.api_base = "http://127.0.0.1:8080/imitate/v1"`

## 限制
- README 顶部明确标注「这个项目已经死了」「以下文档内容已过期，不一定支持（2023-10-24）」。
- 谷歌/微软账号暂不支持登录（其他接口可用）。
- GPT-4 需 arkose_token，社区方案自行解决。
- 免费 warp 容器流量超 1G 自动重启。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。项目已停止维护。