# halitsever/temp-mail-plus-api

- 来源: https://github.com/halitsever/temp-mail-plus-api
- 采集方式: api readme (https://api.github.com/repos/halitsever/temp-mail-plus-api/readme) — HTTP 200（raw HEAD README.md 两次网络失败 TypeError: fetch failed；README 文件名为大写 Readme.md，经 API base64 解码获取）
- 采集时间: 2026-12-04T07:22+08:00
- 能力: 非官方 Temp Mail Plus API 的 Node.js/TypeScript 客户端（MIT，社区项目，非官方出品）。tempmail.plus 的 API 包装：创建临时邮箱地址、读取收件箱、按 mail_id 读取/删除邮件；提供 TEMP_MAIL_DOMAINS 域名列表；自带 TypeScript 类型定义，支持 import 与 require；默认超时 10s 可自定义。
- 用法:
  - 安装: `npm install temp-mail-plus-api`
  - 生成邮箱: `const { email } = TempMail.generateEmail();`（可指定用户名/域名 `generateEmail("halit", "fexpost.com")`）
  - 收件箱: `const inbox = await new TempMail("halit@rover.info").fetchInbox();`
  - 读取邮件: `await tempMail.fetchMailById(mailId);` 删除: `await tempMail.deleteMailById(mailId);`
  - 域名: `import { TEMP_MAIL_DOMAINS } from "temp-mail-plus-api";`
  - 超时: `new TempMail(email, { timeout: 5000 })`
- 限制: 非官方社区项目，不隶属于 Temp Mail Plus；依赖 tempmail.plus 服务可用性；文档见 projects.halit.org。
- 验证: README（API 解码）含安装、generateEmail/fetchInbox/fetchMailById/deleteMailById/域名/超时完整示例，内容自洽。
- 验证状态: 文档/源码分析