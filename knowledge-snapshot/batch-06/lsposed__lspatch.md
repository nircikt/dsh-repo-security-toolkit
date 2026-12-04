# lsposed/lspatch

- 来源: https://github.com/LSPosed/LSPatch
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 分类: 3. 动态插桩与 Hook

## 能力
LSPosed 框架的免 root（Rootless）实现，通过向目标 APK 插入 dex 和 so 来集成 Xposed API。支持 Android 9 起（上限理论上与 LSPosed 相同）。

## 用法
- jar 方式: 下载 `lspatch.jar` → `java -jar lspatch.jar`
- manager 方式: 安装 `manager.apk` 到 Android 设备，按 manager 指引操作
- 稳定版见 GitHub Releases；canary 见 GitHub Actions（debug 仅 Actions）

## 限制
- 最低 Android 9；上限理论同 LSPosed。
- 修改 APK 需重签名，完整性校验/Play Integrity 可能失败。
- 仅用于自有或已授权 App 的测试。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。许可证 GPL-3。