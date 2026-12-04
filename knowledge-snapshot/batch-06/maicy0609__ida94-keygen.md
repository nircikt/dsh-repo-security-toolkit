# maicy0609/ida94-keygen

- 来源: https://github.com/maicy0609/ida94-keygen
- 采集方式: raw HEAD README (HTTP 200)
- 采集时间: 2026-12-04T07:48:08+08:00
- 分类: 6. 破解 / Keygen / 授权 / 补丁

## 能力
IDA Pro 9.4 授权工具，Node.js 与 Python 双实现，输出逐字节一致。生成 `idapro.hexlic` 授权文件，并可按需替换 IDA 核心二进制中内嵌的 RSA-1024 模数，使其接受该签名。签名流程：构造 payload（递归键字典序、无空白 JSON）→ sha256 → 塞 127 字节块偏移 95..127 → 与 32 字节周期 PADKEY 异或 → 首字节置 1 → RSA `m^d mod N` 输出 128 字节。字节序非标准（模数 N 小端读、私钥指数 d 小端读、消息块大端读、签名小端写零填充）。9.4 与旧版差别：9.0–9.3 只需改一个字节（5C→CB），9.4 整块 128 字节等长替换（search/replace 掩码）。Python 版额外循环替换全部模数命中、默认 dry-run、写盘前留 .bak。

## 用法
- Node: `node keygen-9.4.js` → idapro.hexlic（无 dry-run，自动改二进制，先自行备份）
- Python: `python3 keygen-9.4.py`（仅生成）；`--ida-dir <dir>`（只报告）；`--ida-dir <dir> --apply`（真打补丁，留 .bak）；`--name/--email/--version` 自定义；`-o PATH`
- 把 idapro.hexlic 放 IDA 安装目录或 `~/.idapro/ida.hexlic`
- macOS 改 .dylib 后需 `codesign --force --sign - libida.dylib`

## 限制
- 仅供学习研究，请支持正版；二进制补丁改动商业软件授权校验，分发/商用风险自负。
- 依赖 Python 3.10+ / Node.js 18+。
- 字节序/模数位宽等细节不直观，自行"修正"会破坏产物。

## 验证
状态: 文档/源码分析
说明: 仅采集 README，未运行 keygen 或打补丁。README 自带验证命令（cmp 双实现产物、mypy --strict）。