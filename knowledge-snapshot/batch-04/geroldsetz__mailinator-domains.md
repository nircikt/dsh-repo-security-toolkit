# geroldsetz/mailinator-domains

- 来源: https://github.com/geroldsetz/mailinator-domains
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/geroldsetz/mailinator-domains/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:20+08:00
- 能力: 基于 www.block-disposable-email.com 数据每日生成的一次性邮箱域名黑名单。文件 `mailinator_domains_from_bdea.cc.txt` 为 sha1（小写哈希）格式域名列表（如 mailinator.com → f65f8e182b0ecc8a1ec02aff22b2c26fabdb954b），用于检测假订阅者/伪造注册。
- 用法: 下载 txt，将用户邮箱域名做 sha1 小写哈希后与列表比对，命中即判为 mailinator 一次性邮箱；更全数据（>10000 一次性邮箱域名）用官方 API 或现成模块（WordPress/phpBB/Java 等）。
- 限制: 仅覆盖 mailinator.com 托管域名子集；出于防欺诈考虑不公开明文域名（仅哈希）；每日更新取决于上游新增。
- 验证: README 说明数据来源、哈希格式、意图、升级途径，内容自洽。
- 验证状态: 文档/源码分析