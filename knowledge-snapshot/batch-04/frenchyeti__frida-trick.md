# frenchyeti/frida-trick

- 来源: https://github.com/frenchyeti/frida-trick
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/frenchyeti/frida-trick/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:18+08:00
- 能力: 个人 Frida 脚本与技巧合集（Java / Native / TEE）。含 file_access.js（hook java.io.File* 与 libc open/read 观察文件访问并解析 fd→path，可选 dump 数据）、log_to_file.py（把 hook 输出记录到宿主机文件）、按进程名 attach 技巧、Java 栈回溯打印、TEE/QSEE 共享缓冲区观察（frida-trace -I libQSEEComAPI.so）。
- 用法:
  - 按名 attach: `frida -U -p $(frida-ps -U | grep <appname> | tail -n1 | cut -b1-5) -l <script>`
  - 文件访问: 加载 `scripts/file_access.js`，首块 CONFIG 配置 dump 过滤
  - TEE: `cd scripts/qsee; frida-trace -U -p $(frida-ps -U | grep system_server | cut -b1-5) -I "libQSEEComAPI.so"`
- 限制: 脚本为作者自用示例，需按目标修改；file_access.js 的 libc hook 默认关闭；TEE 部分依赖具体设备/进程。
- 验证: README 列出脚本摘要、配置代码、attach/Java/TEE 技巧，内容自洽。
- 验证状态: 文档/源码分析