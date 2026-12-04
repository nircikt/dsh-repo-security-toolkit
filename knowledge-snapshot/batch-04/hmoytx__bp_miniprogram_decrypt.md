# hmoytx/bp_miniprogram_decrypt

- 来源: https://github.com/hmoytx/bp_miniprogram_decrypt
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/hmoytx/bp_miniprogram_decrypt/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:23+08:00
- 能力: Burp 插件，对微信小程序手机快捷登录数据进行解密/修改/加密（微信小程序登录态 AES-CBC/PKCS7 加解密辅助）。
- 用法: 直接添加到 Burp；不支持自动提取 session_key；需自备 session_key 与 iv（获取方法见文章1）。
- 限制: 需手动提供 session_key/iv；若 Java 报 `NoSuchAlgorithmException: Cannot find any provider supporting AES/CBC/PKCS7Padding` 需按文章2 安装无限强度 JCE 策略补丁。
- 验证: README 简短（简介/使用/坑/两篇参考文章链接+截图），自洽。
- 验证状态: 文档/源码分析