# topjohnwu/magisk

- 来源: https://github.com/topjohnwu/magisk
- 采集方式: raw HEAD/main/master README.md 均 404（文件名为大写 README.MD）→ api readme (HTTP 200, base64)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: Android 定制软件套件（GPLv3），支持高于 Android 7.0 的设备。核心：MagiskSU（为应用提供 root 访问）、Magisk Modules（改只读分区）、MagiskBoot（解包/重打包 boot 镜像）、Zygisk（在应用进程中跑代码）。
- 用法: 从 GitHub Releases 下载官方包；安装/构建/文档见 topjohnwu.github.io/Magisk；Zygisk 模块示例见 zygisk-module-sample；bug 报告仅接受 Debug 构建。
- 限制: 非 Google 官方产品；GPLv3；仅 Debug 构建收 bug；翻译贡献在 app/core/src/main/res/values/strings.xml。
- 验证: raw 各分支 README.md 404（实际文件名 README.MD），api readme 200 并解出 base64 内容。