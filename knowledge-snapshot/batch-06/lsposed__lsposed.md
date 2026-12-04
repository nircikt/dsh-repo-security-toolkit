# lsposed/lsposed

- 来源: https://github.com/LSPosed/LSPosed
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 分类: 3. 动态插桩与 Hook

## 能力
Riru / Zygisk 模块，基于 LSPlant 提供 ART hooking 框架，API 与原版 Xposed 一致。可在不改动 APK 的前提下改变系统与 App 行为，模块跨版本/ROM 通用、易撤销（内存改动，停用并重启即恢复）、多模块可改同一处。支持 Android 8.1 ~ 14。

## 用法
1. 安装 Magisk v24+
2. (Riru 版) 安装 Riru v26.1.7+
3. 在 Magisk app 安装 LSPosed
4. 重启
5. 从通知打开 LSPosed manager
6. 启用模块并重启生效

## 限制
- 需 Magisk + Root；Android 8.1~14。
- 仅接受最新 debug build 的 bug 报告。
- 模块仓库为 Xposed-Modules-Repo；社区群不接受 bug 报告。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未安装/运行。许可证 GPL-3。