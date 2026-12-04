# 工作流

## 逆向工作流

### 静态分析链
1. Detect-It-Easy 判格式/壳/编译器
2. capa 规则化能力画像
3. Ghidra 主反编译（+ GhidraMCP/ida-pro-mcp 接 LLM）
4. LIEF 改文件结构/加段/改导入
5. Capstone+Keystone 自定义反汇编/回写
6. BinDiff/Diaphora 版本对照
7. PyGhidra/GhidraMCP 批量注释与重命名

### 动态分析链
1. x64dbg + ScyllaHide/TitanHide 反反调试
2. PE-sieve/HollowsHunter 抓内存注入与脱壳
3. Frida+frida-gum 运行时插桩
4. QBDI/DynamoRIO 指令级覆盖
5. unipacker/FLOSS 自动脱壳与字符串还原
6. strace/bpftrace/System Informer 行为取证
7. mitmproxy + frida-interception-and-unpinning 网络行为对齐

### 移动端链
1. Apktool + jadx 反编译资源与代码
2. dex2jar + Vineflower/bytecode-viewer 更可读 Java
3. Frida + frida-dexdump/dumpDex 内存脱壳
4. objection 免脚本类枚举与 pinning 绕过
5. unidbg 脱机跑 so 算法
6. ProxyPin/whistle + disable-flutter-tls-verification 协议与证书固定
7. KillWxapkg/wxappUnpacker 小程序解密
8. Il2CppDumper/AssetStudio Unity/IL2CPP

## 抓包与协议分析

1. 选代理：桌面 GUI（ProxyPin/whistle/lightproxy）或脚本（mitmproxy）
2. 装证书：mkcert 或应用自带证书安装
3. 移动证书固定：frida-interception-and-unpinning / disable-flutter-tls-verification
4. 抓包并过滤域名
5. 需要改包：whistle/ProxyPin 规则或 mitmproxy 脚本
6. 加密流量：Galaxy Burp 插件
7. 抓包转 OpenAPI：mitmproxy2swagger
8. 记录命令、退出码、样本哈希

## 反代/中转选型

| 场景 | 首选 | 备选 |
|---|---|---|
| LLM 自建中转 | new-api | one-api, sub2api |
| 企业成本治理 | LiteLLM | Portkey Gateway |
| 订阅转换 | subconverter | Sub-Store, subconverter-rs |
| 普通站点反代 | Nginx Proxy Manager | nginx-ui, Caddy |
| 内网穿透 | frp | gost, nps, cloudflared |
| 业务级 API 网关 | APISIX | Kong, Envoy, Tyk |

## 自动化注册测试流水线

1. 出口层：代理池 + 校验器（proxy_pool/Resin/mubeng）
2. 身份层：指纹浏览器/反检测（camoufox/patchright/ShardBrowser）
3. 邮箱资源：自托管邮箱或临时邮箱 API
4. 短信/OTP：接码平台或自建 SMS 网关
5. 验证码：本地 OCR（ddddocr）+ 求解器（Turnstile-Solver/nopecha）
6. 执行引擎：浏览器（patchright/nodriver）或协议（抓包逆向后自写）
7. 调度：worker 绑定 (proxy, fingerprint, mailbox)，按站点限速
8. 落库去重：账号池 + 指纹/邮箱去重
9. 保活：定时登录/刷新 token，失败回退
10. 回归：BotD 或目标站风控反馈做 A/B

> 仅用于用户自有或明确授权的测试环境；产物统一入账号池并保留审计日志。