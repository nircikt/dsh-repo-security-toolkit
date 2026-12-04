# loerting/dalvikus

- 来源: https://github.com/loerting/dalvikus
- 采集方式: raw HEAD README.md 404 → api readme (HTTP 200, README.MD base64)
- 采集时间: 2026-12-04T07:16:52+08:00
- 分类: 1. 逆向工程工具链与合集

## 能力
Dalvikus 是一个用 Compose Multiplatform 构建的现代化 Android 逆向工程与修改工具包，面向希望顺畅检查、编辑、重建 Android 应用的开发者与研究者。功能：打开 APK 与 DEX 文件，无需手动解包即可直接编辑 DEX；带语法高亮的精简语言编辑器；输入时弹出代码补全辅助；明暗主题；多反编译器分析 dalvik 代码；集成 apktool 与 zipalign 进行重签名与部署；内置 ADB 运行器直接在连接设备部署启动应用；树视图/字符串常量/方法与字段引用等搜索工具；浏览资源 ID、XML、更多（apktool）；多语言（英/德/中/印地）。

## 用法
- 环境要求: JDK 11+、Android SDK（build-tools/platform-tools，ADB 与 APK 签名）、Windows/Linux/macOS
- 下载最新 Release 安装，或源码构建: `git clone https://github.com/loerting/dalvikus.git && cd dalvikus && ./gradlew :composeApp:run`

## 限制
- README 注明功能可能随项目演进变化。
- 仅供伦理用途（README 明示 "solely intended for ethical purposes"）。
- 需完整 Android SDK 环境。

## 验证
状态: 文档/源码分析
说明: HEAD README.md 404，改用 api readme 成功（README.MD，master 分支，base64 解码）。未安装/运行。许可证 GPL v3.0。