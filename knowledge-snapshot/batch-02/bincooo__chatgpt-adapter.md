# bincooo/chatgpt-adapter

- 来源 URL: https://github.com/bincooo/chatgpt-adapter
- 采集方式: web_fetch https://raw.githubusercontent.com/bincooo/chatgpt-adapter/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 能力: 把多款 AI 的逆向聊天接口适配为 OpenAI 标准 v1 接口：字节 coze 国际版、new bing copilot、cursor editor、windsurf、qodo、deepseek、Chatbot Arena LMSYS、you、grok、huggingface 绘图；高速流式输出、多轮对话、与 ChatGPT 接口完全兼容。
- 用法要点: 需先 `go install ./cmd/iocgo`（或 `make install`）装中间编译工具；构建/运行加 `-toolexec iocgo`（`go build -toolexec iocgo ./main.go`）；三部曲 `make install` → `make build` → `./bin/[os]/server -h`；Docker `docker run -p 8080:8080 -v ./config.yaml:/app/config.yaml ghcr.io/bincooo/chatgpt-adapter:latest`；systemctl 自启；文档 bincooo.github.io/chatgpt-adapter。
- 限制: 逆向接口，稳定性随上游变化；README 声明仅测试学习、禁商用、不保证合法性；需 Go 工具链与 iocgo。
- 验证状态: ok（README 抓取成功，HTTP 200）