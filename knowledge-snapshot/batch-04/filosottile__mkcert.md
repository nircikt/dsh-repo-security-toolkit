# filosottile/mkcert

- 来源: https://github.com/filosottile/mkcert
- 采集方式: raw HEAD README (https://raw.githubusercontent.com/filosottile/mkcert/HEAD/README.md) — HTTP 200
- 采集时间: 2026-12-04T07:17+08:00
- 能力: 生成本地受信任的开发证书。自动创建并安装本地 CA 到系统根存储，为指定域名生成 locally-trusted 证书；支持多域名/通配符、S/MIME、客户端证书、ECDSA、PKCS#12(.p12)、CSR；支持 macOS/Windows/Linux 系统存储及 Firefox/Chrome/Java。
- 用法:
  - 安装 CA: `mkcert -install`
  - 生成证书: `mkcert example.com "*.example.com" example.test localhost 127.0.0.1 ::1`
  - 自定义输出: `mkcert -key-file key.pem -cert-file cert.pem example.com`
  - 查看 CA 目录: `mkcert -CAROOT`
  - Node 使用: `export NODE_EXTRA_CA_CERTS="$(mkcert -CAROOT)/rootCA.pem"`
- 限制: 仅供开发用途，不得用于生产或终端用户机器；`rootCA-key.pem` 拥有拦截本机安全请求的完整权限，切勿分享；不自动配置服务器使用证书；Firefox 支持仅 macOS/Linux。
- 验证: README 示例命令与输出完整，含安装/高级选项/移动端/Node 集成说明，文档自洽。
- 验证状态: 文档/源码分析