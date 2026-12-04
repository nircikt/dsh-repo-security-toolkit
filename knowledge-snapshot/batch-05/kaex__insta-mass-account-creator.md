# kaex/insta-mass-account-creator

- 来源: https://github.com/kaex/insta-mass-account-creator
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/kaex/insta-mass-account-creator/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- Instagram 批量账号创建与批量关注脚本（PHP）。
- 功能一：创建账号（随机姓名与用户名，年龄 18+）。
- 功能二：用已创建账号批量关注指定账号。

## 用法
- 仅支持 SOCKS5 代理；建议 CLI 使用。
- 参数：`-l` 创建数量上限，`-p` 代理文件路径。
- 示例：`php start.php -l 5 -p proxies.txt`。
- 运行时选择功能（1 创建 / 2 关注）。

## 限制
- README 声明为研究项目，作者不对使用负责，账号可能因滥用被封。
- 新账号未验证手机号，约 1-24 小时后可能触发 Instagram challenge 限制。
- 仅支持 SOCKS5 代理，依赖第三方 Instagram 风控。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
