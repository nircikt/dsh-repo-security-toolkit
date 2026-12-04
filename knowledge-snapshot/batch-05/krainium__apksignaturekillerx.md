# krainium/apksignaturekillerx

- 来源: https://github.com/krainium/apksignaturekillerx
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/krainium/apksignaturekillerx/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- 下一代 APK 内应用签名校验绕过（ApkSignatureKillerEx 的现代重写），用于安全研究与防御研究。
- 伪造应用自身代码读取的签名证书信息；不伪造平台或远程服务器验证的内容（Play Integrity、服务端 attestation）。
- 覆盖四条签名读取路径：API（getPackageInfo().signatures）、SIGNINFO（signingInfo，API 28+）、APK（ZipFile 读 META-INF/*.RSA）、SVC（裸 svc #0 openat）。
- SVC 拦截三层：SVC 二进制补丁（扫描 .so 中的 svc #0 改写跳转 trampoline）、Antikill Seccomp（BPF 过滤 kill/tgkill）、Seccomp openat 重定向（SIGSYS 陷阱）。
- 反检测：过滤 /proc/self/maps、mountinfo、environ、status，隐藏 wrap.* 属性与产物文件，保护信号处理器，阻止自我终止调用。
- 设备指纹伪造（DeviceSpoof，反射改 Build 字段）。
- 部署模式：标准重打包模式、LD_PRELOAD + bind mount 模式（对抗 VMP 加固，需 root）。
- 宿主 adb 工具（raw smart-socket 协议，无 adb 二进制依赖）。

## 用法
- 标准模式：原签名 APK 打包为 `assets/killerx/origin.apk`，重新签名安装，在 `attachBaseContext` 调用 `SignatureKillerX.install(...)`。
- LD_PRELOAD + bind mount：adb 推送 so 与 origin.apk 到 /data/local/tmp，创建 wrap.sh（export LD_PRELOAD），`mount -o bind` 原 APK 覆盖 base.apk，`setprop wrap.<pkg>` 后启动。
- 特性级别：`/data/local/tmp/.killerx_level`（3-7 级）。
- 构建：`./gradlew :app:assembleDebug`，或 NDK 单独编译 libkillerx.so（含 ByteHook）。
- 预编译 demo：`killerx-demo.apk`（fake.jks 签名）。
- 宿主验证：`./host/killerx.sh`。

## 限制
- 许可证：MIT。
- LD_PRELOAD + bind mount 需 root（adb shell）。
- SVC 二进制补丁只覆盖静态 svc 位点，VMP 动态生成指令靠 bind mount 兜底。
- Seccomp openat 重定向与 VMP 加固不兼容（bind mount 模式下自动禁用）。
- 标准重打包模式下 Play Integrity 应用识别会失败（Google 看到攻击者证书）；bind mount 模式保留原证书则自然通过。
- GOT/PLT 内联 hook 检测、PairIP VM 完整性、原生硬编码哈希校验尚未处理。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。README 自带 emulator/redroid、Ijiami VMP、Pixel 8a（AWS Device Farm）、S24 Ultra（Firebase Test Lab）的测试结果记录。
