# jz-darkal/androidhttpcapture

- 来源: https://github.com/jz-darkal/androidhttpcapture
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/jz-darkal/androidhttpcapture/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- Android 网络诊断与抓包工具，可视为移动端 Fiddler。
- 设备端 HTTP/HTTPS 抓包、HAR 导出、DNS/Ping/TraceRoute 诊断、响应修改、Host 配置、WebView 调试、系统代理抓其他应用流量。
- 抓包内容含请求/响应头、Cookie、Body，JSON 自动格式化；分享打包为 HAR（ZIP）。
- 多输入方式：导航菜单、地址栏、二维码、Schema 启动（`jdhttpmonitor://webview?param=...`）。
- 环境切换（普通浏览器/微信/QQ）、Console 日志查看、网络工具。

## 用法
- 安装 CA 证书以捕获 HTTPS（路径 `/har/littleproxy-mitm.pem`），新版 Android 需手动安装。
- 系统代理抓其他应用：将手机代理设为 `127.0.0.1:8888`。
- HAR 分析：导入 Fiddler 或使用在线 HAR viewer。
- 基于 Netty 与 browsermob-proxy 实现（含 Android 适配修改）。

## 限制
- 许可证：MIT。
- 当前仅支持 HTTP 响应修改（HTTPS 修改有限，可能出现 ERR_CONTENT_LENGTH_MISMATCH）。
- 信任所有服务器证书，无校验。
- README 声明仅用于合法开发/调试/测试/教育，需授权。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
