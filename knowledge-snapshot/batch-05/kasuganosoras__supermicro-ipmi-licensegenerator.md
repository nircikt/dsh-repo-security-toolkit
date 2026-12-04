# kasuganosoras/supermicro-ipmi-licensegenerator

- 来源: https://github.com/kasuganosoras/supermicro-ipmi-licensegenerator
- 采集方式: raw HEAD README.md（https://raw.githubusercontent.com/kasuganosoras/supermicro-ipmi-licensegenerator/HEAD/README.md），HTTP 200
- 采集时间: 2026-12-04
- 验证状态: 文档/源码分析

## 能力
- SuperMicro（超微）主板 IPMI 高级功能授权解锁 Key 生成工具，多语言实现。
- 授权原理：以 IPMI BMC MAC 地址为 16 进制字符串转二进制，用 HMAC+SHA1 计算散列，取前 24 位作为授权密钥。
- 提供在线版（https://tql.ink/ipmi/）与 API（`https://tql.ink/ipmi/api.php?mac=<BMC MAC>`）。
- 多语言：PHP、Python、Go、Java、JavaScript 版本。

## 用法
- 命令行：`命令 <你的 BMC MAC>`，如 `java main <MAC>`。
- PHP 类引用：`include('supermicro.php'); $supermicro = new Supermicro(); echo $supermicro->getLicense("MAC");`。
- 一行命令：`echo -n 'MAC' | xxd -r -p | openssl dgst -sha1 -mac HMAC -macopt hexkey:8544E3B47ECA58F9583043F8 | awk '{print $2}' | cut -c 1-24`。
- 激活：登录 IPMI → Other → Activate License，填入生成的 License Key。

## 限制
- 许可证：MIT。
- 仅针对 SuperMicro IPMI 授权机制，用于解锁其高级功能（在线更新 BIOS、RAID 管理等）。
- 依赖 BMC MAC 地址，需登录主板 IPMI 首页获取。

## 验证
- 仅基于 README 采集，未在本机安装或运行；验证状态记为「文档/源码分析」。
