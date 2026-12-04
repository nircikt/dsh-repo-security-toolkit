# littlegoophy/supermicro-ipmi-keygen

- 来源: https://github.com/littlegoophy/supermicro-ipmi-keygen
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:16:52+08:00
- 分类: 6. 破解 / Keygen / 授权 / 补丁

## 能力
基于 MAC 地址生成 Supermicro IPMI license key 的 keygen。使用 HMAC-SHA1 算法，以 MAC 地址为输入、通过密钥计算哈希（密钥由 P.Kleissner 在文档中给出）。Go 实现。

## 用法
```
go build keygen.go
./keygen "MAC ADDRESS"
```

## 限制
- 仅针对 Supermicro IPMI 授权，输入为网卡 MAC 地址。
- 需 Go 环境编译。
- 属授权绕过性质，仅限自有/授权设备测试。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未编译/运行。