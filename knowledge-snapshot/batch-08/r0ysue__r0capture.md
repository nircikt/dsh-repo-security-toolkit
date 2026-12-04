# r0ysue/r0capture

- 来源: https://github.com/r0ysue/r0capture
- 采集方式: raw HEAD README (HTTP 200)
- 时间: 2026-12-04T07:18+08:00
- 能力: 安卓应用层抓包通杀 Frida 脚本。无视证书校验/绑定，通杀 TCP/IP 四层模型应用层全部协议（Http/WebSocket/Ftp/Xmpp/Imap/Smtp/Protobuf 及 SSL 版本），通杀 HttpUrlConnection/Okhttp1-3-4/Retrofit/Volley 等框架，无视加固（整体壳/二代壳/VMP）；附收发包函数定位、客户端证书导出、非标准端口连接(-H)。2026.3 支持 frida17。
- 用法: Spawn `python3 r0capture.py -U -f com.coolapk.market -v`；Attach 存 pcap `python3 r0capture.py -U 酷安 -v -p iqiyi.pcap`；证书导出须 Spawn + 存储权限，导出 /sdcard/Download/包名xxx.p12（密码 r0ysue）。
- 限制: 仅安卓真机 7-16，禁模拟器；不支持自带 SSL 框架（WebView/小程序/Flutter）、HTTP/2/3、多进程（需 Child-gating）；基于 frida_ssl_logger。
- 验证: HTTP 200，README 含更新日志与运行截图。