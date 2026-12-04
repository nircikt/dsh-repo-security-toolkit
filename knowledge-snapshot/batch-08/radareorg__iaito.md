# radareorg/iaito

- 来源: https://github.com/radareorg/iaito
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:18+08:00
- 能力: radare2 官方图形界面（Qt5/6），iaito 为 Cutter 前身。基于 r2 全部插件/脚本，侧重简洁、命令对齐、快捷键；取证、bindiff、二进制补丁，非仅静态反汇编；含 r2sleigh 反编译器 dock；桌面 + 移动（iOS/Android 实验性）触摸 UI；可作 r2 插件在 shell 内启动复用 Core。
- 用法: Flatpak `flatpak install flathub org.radare.iaito`；源码 `./configure && make && make run`（依赖 radare2 + qt5/qt6）；macOS 修签名 `sudo xattr -c /Applications/iaito.app && codesign --force --deep --sign - ...`；r2 插件 `make plugin` 后 `r2 /bin/ls > iaito`。
- 限制: 需先装 radare2；移动端为实验性、原生调试禁用；iOS 构建需 macOS+Xcode。
- 验证: HTTP 200，README 含安装/编译/移动端说明与截图。