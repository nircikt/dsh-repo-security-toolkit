# devwaseem/tempbox

## 元数据
- **仓库**: devwaseem/tempbox
- **区间**: batch-03 第 96 个（84–125）
- **来源**: https://raw.githubusercontent.com/devwaseem/tempbox/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04（Asia/Singapore）
- **许可证**: MIT

## 能力
- TempBox：Mac 原生即时一次性邮箱应用，基于 Mail.tm 服务。
- 功能：原生 Mac App、创建多个账号、下载邮件原文（message source）、下载附件、新消息通知、未读过滤。
- 依赖：`MailTMSwift`（devwaseem/MailTMSwift，核心 API 封装）、`Resolver`（hmlongco/Resolver，依赖管理）。
- 定位：需要临时邮箱的场景（注册验证、隐私保护等），免网页操作的桌面端方案。

## 用法
- 从 GitHub Releases 下载安装包，或自行构建；运行后创建 Mail.tm 账号即可收发一次性邮箱。
- 贡献流程：先开 issue 提出变更，获批准后 fork、改 `development` 分支、提交 PR。

## 限制
- 仅支持 macOS（原生 Mac app），无 Windows/Linux 版本。
- 依赖外部 Mail.tm 服务，邮箱可用性与邮件接收受 Mail.tm 平台限制。
- 需要 macOS 平台与相应构建环境；README 无详细构建/安装命令。
- 作者接受捐赠（PayPal），非商业支持项目。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未在 macOS 上安装实测。
