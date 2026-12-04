# kong/insomnia

- 来源: https://github.com/kong/insomnia
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/kong/insomnia/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 开源、跨平台的 API 客户端，支持 GraphQL、REST、WebSockets、SSE、gRPC 及其他 HTTP 兼容协议。
- 调试、设计（原生 OpenAPI 编辑器与预览）、测试（测试套件与集合运行器）、Mock（云端或自托管）、CI/CD（Insomnia CLI）、协作。
- 存储选项：本地 Vault（100% 本地）、Git Sync、Cloud Sync（可选端到端加密）。
- Private Environments 功能，环境配置始终本地存储。
- 插件生态（Plugin Hub）、第三方社区项目。

## 用法
- 下载：Mac/Windows/Linux，见 https://insomnia.rest。
- 无需账号可用本地 Scratch Pad；完整功能可免费创建账号。
- 开发：`npm i`、`npm run lint`、`npm run type-check`、`npm test`、`npm run dev`。
- Inso CLI：`npm run inso-start`，`./packages/insomnia-inso/bin/inso -v`。
- Linux 可能需要 libfontconfig-dev / libcurl-devel。

## 限制
- 许可证：Apache-2.0。
- 部分高级功能（无限协作、Git Sync、组织、SAML/OIDC）需订阅。
- 面向 API 调试与开发，非反代网关。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
