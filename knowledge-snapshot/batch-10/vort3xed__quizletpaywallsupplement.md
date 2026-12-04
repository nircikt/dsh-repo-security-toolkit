# 知识卡片：vort3xed/quizletpaywallsupplement

- 来源：https://raw.githubusercontent.com/vort3xed/quizletpaywallsupplement/HEAD/README.md
- 采集方式：web_fetch（进程内），HTTP 200
- 采集时间：2026-12-04T07:25:00+08:00

## 能力
QuizletPaywallSupplement：一个 Chrome 扩展，配合 Quizlet 付费墙绕过使用时，移除「验证邮箱」提示；另提供「remove blur」按钮，让未登录用户也能查看 Quizlet 闪卡（Quizlet 强制注册才显示闪卡）。

## 用法要点
- 安装：Chrome `chrome://extensions/` → 开启开发者模式 → 「加载已解压的扩展程序」→ 选包含这些文件的文件夹。
- 使用：Quizlet 要求验证邮箱时点扩展图标 → 「Remove Email Verification Request」；注意此后滚轮/滚动条失效，需用扩展弹窗内置的「scroll down/up」按钮。
- 适用：Chrome、Textbook Solutions 页面。

## 限制
- 无显式开源许可证文件（默认保留所有权利）。
- 依赖 Quizlet 页面结构，站点改版可能失效。
- 仅用于本人账户/授权测试。

## 验证
- README 原文已落盘（本文件），raw HEAD HTTP 200。
- 未在本机加载扩展（shell 不可用）。