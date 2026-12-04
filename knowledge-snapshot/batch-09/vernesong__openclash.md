# vernesong/openclash

- 来源: https://github.com/vernesong/openclash
- 采集方式: raw HEAD README.md (HTTP 200)
- 时间: 2026-12-04T07:48:08+08:00
- 能力: OpenWrt 上的 LuCI 插件，管理 Mihomo(Clash Meta) 内核。兼容 SS/SSR/VMess/VLESS/Trojan/Snell/TUIC/Hysteria 等；redir-host/fake-ip/混合/TUN 模式，iptables 与 nftables；多订阅 + Subconverter 转换、多配置切换/编辑/备份/恢复/Age 加密、黑白名单、流媒体自动选线、模块化覆写 YAML。
- 用法: LuCI 系统→软件包上传 *.ipk/*.apk 安装，服务→OpenClash 导入订阅启动；或命令行 opkg/apk 装依赖 + 从 Release 下载安装；源码用 OpenWrt SDK 编译 luci-app-openclash。
- 限制: MIT；需 OpenWrt 18.06+ 与相应依赖（luci/dnsmasq-full/ruby-yaml/kmod-tun 等）；首次需下内核。
- 验证: raw HEAD 200。