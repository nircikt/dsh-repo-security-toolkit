# maldev-academy/dumpbrowsersecrets

- 来源: https://github.com/maldev-academy/dumpbrowsersecrets
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 8. 批量注册 · 自动化基座

## 能力
从现代 Chromium（Chrome/Edge/Brave）与 Gecko（Firefox/Opera/Opera GX/Vivaldi）浏览器提取浏览器存储数据：refresh tokens、cookies、保存的凭据、信用卡、自动填充、浏览历史、书签。改进自 DumpChromeSecrets，两组件：
1. 可执行 `DumpBrowserSecrets.exe`：创建无头 Chromium 进程，经 Early Bird APC 注入 DLL 取回密钥（Chromium 系为 App-Bound key，Opera/Vivaldi 为 DPAPI key），解析磁盘 SQLite/JSON 解密；非 Chromium（Firefox）直接处理不注入。
2. DLL `DllExtractChromiumSecrets.dll`：用 IElevator COM 接口解密 App-Bound 加密 key，返回 app_bound_encrypted_key / encrypted_key 给可执行文件。
特性：编译期字符串混淆 + API 哈希规避静态分析；NtCreateUserProcess 的 PPID 与参数欺骗（手动 CSRSS 注册）；自研 SQLite3 文件格式解析器 SQLoot（>v1.1.1）；句柄复制绕过运行浏览器文件锁；用签名加密输出包便于离线解密。

## 用法
```
DumpBrowserSecrets.exe                                        Extract 16 Entries From The Default Browser
DumpBrowserSecrets.exe /b:chrome /b:edge /spoof /e:100        Extract 100 From Chrome And Edge With PPID Spoofing
DumpBrowserSecrets.exe /b:firefox /e:all /enc:SIG213          Extract All From Firefox To Encrypted Pack
DumpBrowserSecrets.exe /b:all /e:all /enc:0xCAFEBABE          Extract All From All Browsers To Encrypted Pack
DumpBrowserSecrets.exe /dec:0xCAFEBABE /i EncPack-XXXXX.bin   Decrypt Pack To JSON Files
```
选项: `/b:<browser>`（可多次）、`/enc:<sig>`、`/spoof`、`/e:<count>`、`/dec:<sig>`、`/i <file>`。

## 限制
- 属凭据窃取/数据收集工具，仅用于自有/授权测试环境与安全研究。
- 针对 Windows 浏览器特定路径与加密模型（V20/V10/DPAPI/NSS），浏览器版本/路径变化可能失效。
- 依赖注入与无头进程，需相应权限。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未编译/运行。作者标注 DumpChromeSecrets 为其前身。