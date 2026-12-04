# keygen-sh/keygen-api

- 来源: https://github.com/keygen-sh/keygen-api
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/keygen-sh/keygen-api/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- Keygen：公平源代码（Fair Source）软件许可与分发 API，为桌面应用、服务器应用、本地软件等添加许可证密钥验证、权益（entitlements）与设备激活。
- 两个版本：Keygen CE（社区版，免费自托管，个人与商业可用）与 Keygen EE（企业版，需许可，含请求日志、事件日志、环境、权限、导入导出、OCI/Docker、SSO/SAML）。
- 托管云服务 Keygen Cloud；CE 与 Cloud 同代码库，CE 为低频 LTS 式发布。
- 提供自托管文档、开发（Rails）搭建、测试（RSpec/Cucumber）说明。

## 用法
- 托管：使用 Keygen Cloud。
- 自托管 CE：参考 self-hosting 文档。
- 开发：设置 `SECRET_KEY_BASE`、加密密钥，`bundle` 安装依赖，`bundle exec rails keygen:setup`，`bundle exec rails server`，`bundle exec sidekiq`。
- 测试：`bundle exec rake test`、`test:cucumber`、`test:rspec`。

## 限制
- 许可证：Fair Core License（FCL），非完全开源；2 年后自动转为 Apache 2.0 开源。
- CE 社区支持无保证，EE 需购买许可。
- 面向软件授权/许可管理场景。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
