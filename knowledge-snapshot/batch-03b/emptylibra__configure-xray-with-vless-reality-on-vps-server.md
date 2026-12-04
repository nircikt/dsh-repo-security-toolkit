# emptylibra/configure-xray-with-vless-reality-on-vps-server

## 元数据
- **仓库**: emptylibra/configure-xray-with-vless-reality-on-vps-server（实际仓库名 EmptyLibra/Configure-Xray-with-VLESS-Reality-on-VPS-server）
- **区间**: batch-03b 第 114 个（105–125）
- **来源**: https://raw.githubusercontent.com/EmptyLibra/Configure-Xray-with-VLESS-Reality-on-VPS-server/master/ReadMe.md （HTTP 200；raw HEAD 404 → api.github.com readme 返回 master/ReadMe.md → 降级 master 分支成功）
- **采集方式**: web_fetch raw HEAD（404）→ api.github.com readme → raw master/ReadMe.md
- **采集时间**: 2026-12-04T08:06+08:00（Asia/Singapore）
- **许可证**: 未在 README 声明

## 能力
- 一份用 Obsidian（Minimal 主题，Markdown 语法）撰写的**长篇教程**：在自有 VPS 上用 3X-UI 面板配置 **Xray（VLESS + XTLS-Reality）** 服务端与客户端，2024–2025 版本。
- 仓库结构：
  - `TLSScaner`：寻找适合伪装的站点（整合自 XTLS/RealiTLScanner 作者的扫描器）。
  - `resources`：文档插图。
  - `Сохранённые_источники`（保存的来源）：以 HTML 保存的绕过封锁相关文章与来源。
  - `Инструкция...md` / `.pdf`：完整配置教程的 Markdown 源与 PDF 转换版。
  - Releases：提供含 PDF 与 md 压缩包的最终发布。
- 内容体系（俄语，含完整目录）：
  - 理论部分（4 篇）：VPS/代理/VPN 概念、XRay/VLESS/XTLS-Reality/3X-UI 是什么、客户端应用要点、安全基础。
  - 实操 8 步：选择购买 VPS/VDS → IP 检查与连接 → 基础设置与服务器安全 → 选择伪装站点 → 安装 3X-UI 面板 → 通过 3X-UI 配置 VLESS-Reality → 客户端配置（电脑与手机）→ 可选附加功能（to do）。
  - 附录：客户端路由规则；Android Nekobox 的路由与配置文件内容。
  - 结尾附使用来源清单与"如何改进"。

## 用法
- 阅读主教程 md（或 Releases 中的 PDF/压缩包），按 8 个步骤在自有 VPS 上部署 3X-UI 并配置 VLESS + XTLS-Reality，再在电脑/手机客户端导入配置。
- 使用 TLSScaner 扫描适合伪装的站点；参考附录的路由规则模板。
- 问题可在 Discussions（"问答"话题）或 Issues 反馈。

## 限制
- README 本身只是索引与目录（俄语），详细教程在同仓库的独立 md/pdf 中；正文为俄语，中文用户需翻译或依赖其他资料。
- 第 8 步"可选附加功能"标注 to do，内容未完成。
- 依赖第三方工具与面板（3X-UI、RealiTLScanner、Nekobox），版本演进后步骤可能过时。
- 未声明许可证；教程涉及代理/翻墙配置，需自行遵守当地法律与服务条款。
- 无任何自动化脚本/测试，纯文档型仓库，维护依赖作者更新。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200，经 api 降级到 master/ReadMe.md），未运行实测。
