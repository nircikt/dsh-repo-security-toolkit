# maldev-academy/dumpchromesecrets

- 来源: https://github.com/maldev-academy/dumpchromesecrets
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 8. 批量注册 · 自动化基座

## 能力
从现代 Chrome 提取数据：refresh tokens、cookies、保存的凭据、自动填充、浏览历史、书签。两组件：
1. `DumpChromeSecrets.exe`：创建无头 Chrome 进程，经 Early Bird APC 注入 DLL，通过命名管道接收数据。
2. `DllExtractChromeSecrets.dll`：在 Chrome 进程上下文内用 IElevator COM 接口解密 Chrome 127+ 引入的 App-Bound Encryption（app_bound_encrypted_key 存于 Local State），再从 SQLite 库提取解密。
数据覆盖：App-Bound Key（Local State，DPAPI+IElevator）、Cookies/Logins/Tokens（AES-256-GCM v20）、Autofill/History（无加密）、Bookmarks（JSON）。

## 用法
```
DumpChromeSecrets.exe                        Extract 16 Entry To ChromeData.json
DumpChromeSecrets.exe /all                   Export All Entries
DumpChromeSecrets.exe /o Output.json /all    Extract All To Output.json
```
选项: `/o <file>`、`/all`、`/?`。

## 限制
- **项目已不再维护**，README 顶部 IMPORTANT 提示改用支持 Chrome/Edge/Brave/Firefox/Opera/Opera GX/Vivaldi 的 DumpBrowserSecrets。
- 仅针对 Chrome；其他浏览器用其继任者。
- 属凭据提取工具，仅用于自有/授权测试。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未编译/运行。已标记为不再维护，建议以 DumpBrowserSecrets 为准。