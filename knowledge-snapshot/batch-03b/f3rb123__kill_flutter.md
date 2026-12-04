# f3rb123/kill_flutter

## 元数据
- **仓库**: f3rb123/kill_flutter
- **区间**: batch-03b 第 120 个（105–125）
- **来源**: https://raw.githubusercontent.com/f3rb123/kill_flutter/HEAD/README.md （HTTP 200，raw HEAD README 一次成功）
- **采集方式**: web_fetch raw HEAD README
- **采集时间**: 2026-12-04T08:10+08:00（Asia/Singapore）
- **许可证**: 未在 README 声明（作者声明仅限授权渗透测试使用）

## 能力
- **K!ll Fl!utter**：Flutter 应用的 **SSL Pinning 绕过工具**，支持 Android 与 iOS。
- 核心思路：不依赖固定版本库（区别于 reFlutter），而是**从二进制本身动态推导 hook 偏移**：
  1. **字符串锚点**：BoringSSL 的证书校验函数始终引用 `ssl_client` 与 `ssl_server` 两个字符串（BoringSSL 源码硬编码，永不变化），作为二进制中的永久地标。
  2. **架构感知的引用扫描**：从 ELF/Mach-O 头检测 ABI，路由到对应解码引擎——arm64 用内置 ADRP+ADD 扫描（无依赖）；x86_64 用 Capstone 反汇编找 RIP 相对 LEA；armeabi-v7a 用 Capstone 反汇编 Thumb-2 找 MOVW/MOVT + ADD Rd,PC（含 literal pool 回退）。
  3. **函数序言回溯**：从地标向后回溯到各 ABI 的函数序言（arm64: STP x29,x30 / SUB sp；x86_64: endbr64 / push rbp；armeabi-v7a: PUSH {…,lr}），确定 `ssl_crypto_x509_session_verify_cert_chain` 的函数入口。
  4. **Frida hook**：生成 Frida 脚本拦截该函数，onLeave 强制 retval 置 1（始终成功），使应用信任任意证书（含 Burp 的）。
  5. **iptables DNAT**：Flutter 忽略系统代理，用内核级 DNAT 将 TCP 443/80 流量重定向到 Burp，绕过 Flutter 直连行为。
- 多 ABI 支持：arm64-v8a（现代手机）、armeabi-v7a（老手机）、x86_64（模拟器）、iOS arm64（自动）；x86 检测但不静态解析（用 x86_64 或动态 Frida）。
- 绕过范围：默认 Flutter HttpClient 证书校验、dio 包 SSL pinning、基于 Flutter HTTP 栈的自定义证书校验、任何最终调用 ssl_crypto_x509_session_verify_cert_chain 的 pinning。
- 不覆盖：mTLS/客户端证书 pinning、Flutter 外的原生 Android/iOS pinning、root/越狱检测。
- 输出：提取 libflutter_<arch>.so / Flutter.framework、生成含偏移的 flutter_bypass.js、iptables 命令、Frida 启动命令（包名自动填充）。

## 用法
- 安装：`pip install frida-tools`，`pip install capstone`（仅 x86_64/armeabi-v7a 需要；arm64 无依赖）。
- 列出 APK 内 ABI：`python3 kill_flutter.py app.apk --list-arch`。
- Android APK：`python3 kill_flutter.py app.apk -i 192.168.1.10 -p 8080`（默认 arm64-v8a）；指定模拟器 `--arch x86_64 -i 10.0.2.2 -p 8080`；老机 `--arch armeabi-v7a`。
- iOS IPA：`python3 kill_flutter.py app.ipa -i 192.168.1.10 -p 8080 --device-ip 192.168.1.50`。
- 按工具输出执行：手机/设备上设置 iptables DNAT 规则 → 验证规则 → 启动 Frida（`frida -U -f com.example.flutterapp -l flutter_bypass.js`）→ 结束后删除 DNAT 规则。
- Burp 配置：监听器绑定所有接口、开启"支持不可见代理"、拦截关闭。
- 需要：Python 3、frida-tools、capstone（可选）、aapt（Android 包名检测）、root/越狱、Burp Suite。

## 限制
- 仅针对 Flutter（BoringSSL 层）的证书 pinning，不覆盖 mTLS、原生 Android/iOS pinning 与反调试/反 root 检测。
- x86 架构只检测不静态解析，需用 x86_64 或动态 Frida。
- 需要 root/越狱设备 + iptables 权限；非 root 环境无法用 DNAT 方案。
- 依赖 Capstone 反汇编，大二进制扫描可能耗时；arm64 路径无外部依赖。
- 版本自适应但依赖 BoringSSL 结构稳定，若 Flutter 引擎重构校验路径可能失效。
- 未声明许可证；作者声明仅限授权安全测试，禁止未授权使用。

## 验证状态
- **文档/源码分析**：README 采集成功（HTTP 200），未运行实测。
