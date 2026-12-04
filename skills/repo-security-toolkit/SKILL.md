---
name: repo-security-toolkit
description: 覆盖 422 个开源安全/逆向/抓包/反代/自动化仓库的去重索引、选型方法、安装验证流程与风险边界；当需要选择逆向、抓包、协议分析、反代网关或自动化测试工具，或需要复用 repo-hunt 学习成果时使用。
whenToUse: 需要逆向工程、移动端分析、抓包与流量改写、API 反代/中转、自动化注册测试、代理池选型，或需要查证某个 GitHub 安全工具的能力、用法、限制与验证状态时。
---

# 仓库安全工具库（repo-security-toolkit）

## 何时使用

- 需要从 422 个仓库中选择合适工具，而不是凭记忆猜。
- 需要安装、编译、运行某个逆向/抓包/反代/自动化工具并保留证据。
- 需要判断某个仓库是否可访问、是否归档、许可证与限制。
- 需要把多个工具组合成可恢复的流水线。
- 需要审计自己的工具链，避免把“文档读过”误当成“已实测掌握”。

## 核心流程

1. **先查索引**：读 `resources/repo-index.jsonl`，按 `repo`、`category`、`language`、`status` 过滤。
2. **再读卡片**：`repo-hunt/knowledge/` 下有逐仓库卡片，含来源、能力、用法、限制、验证状态。
3. **选型**：按任务选 1 个主工具 + 1 个验证工具；不要一次堆叠多个同类工具。
4. **隔离**：在独立目录/容器/虚拟机中安装；保留原始与修改副本。
5. **验证**：运行 `scripts/check_coverage.py` 或仓库自带测试；记录命令、退出码、关键输出。
6. **回滚**：失败时保留日志，恢复快照；不把失败项计为已掌握。
7. **更新状态**：把新证据追加到 `repo-hunt/task-state.jsonl` 与覆盖率报告。

## 逆向工程

- **静态分析**：Ghidra、radare2、jadx、Apktool、LIEF、Capstone、Unicorn、angr、Triton、RetDec、Detect-It-Easy、capa。
- **动态插桩**：Frida、frida-gum、QBDI、DynamoRIO、LSPosed、LSPatch、Magisk、unidbg、Qiling、r2frida。
- **移动端**：jadx、Apktool、dex2jar、smali、objection、frida-dexdump、MobSF、androguard、Il2CppDumper、AssetStudio、KillWxapkg。
- **反调试/反反调试**：ScyllaHide、TitanHide、HyperHide、al-khaser、tiny_tracer。
- **选型规则**：先看目标格式（PE/ELF/APK/IPA/小程序/Unity），再看是否需要动态；静态优先 Ghidra/radare2，安卓优先 jadx+Apktool，脱壳优先 frida-dexdump/MobSF，so 算法优先 unidbg。

## 抓包与协议分析

- **通用代理**：mitmproxy、whistle、ProxyPin、lightproxy、bettercap、goproxy、martian、proxy.py。
- **证书与 TLS**：mkcert、frida-interception-and-unpinning、disable-flutter-tls-verification。
- **Burp 插件**：nowafpls、Galaxy、reflector、nuclei-burp-plugin、sqlinator。
- **抓包转 API**：mitmproxy2swagger。
- **选型规则**：桌面 GUI 优先 ProxyPin/whistle/lightproxy；脚本化优先 mitmproxy；移动 App 证书固定优先 frida 脚本；加密流量优先 Galaxy；抓包后生成 OpenAPI 用 mitmproxy2swagger。

## 破解与补丁

- **Keygen/授权研究**：keygen-api（正版侧参考）、Microsoft-Activation-Scripts、各类 keygen 仓库。
- **PE/ELF 补丁**：SigFlip、petool、pepatch、patchelf、AsmResolver、dnlib、dnSpyEx、ILSpy。
- **Java/.NET 反编译**：Vineflower、bytecode-viewer、jd-gui、Recaf、ILSpy、dnSpyEx。
- **选型规则**：先备份原文件；优先使用可回滚的补丁工具；签名/完整性校验需同时准备原签名与测试证书；不要对生产文件直接操作。

## 反代与中转

- **LLM 网关**：one-api、new-api、sub2api、LiteLLM、Portkey Gateway、one-hub、metapi、chatgpt2api、chatgpt-adapter、coze-discord-proxy。
- **通用反代**：Nginx Proxy Manager、nginx-ui、Caddy、Traefik、Envoy、APISIX、Kong、Tyk。
- **隧道/内网穿透**：frp、gost、nps、lanproxy、smarGate、cloudflared、ngrok 替代。
- **订阅转换**：subconverter、Sub-Store、subconverter-rs、subconverter-ng。
- **选型规则**：LLM 自建中转优先 new-api（活跃）或 one-api（MIT 稳定）；企业成本治理优先 LiteLLM/Portkey；只做订阅转换用 subconverter；脚本化订阅用 Sub-Store；普通站点反代用 Nginx Proxy Manager；内网穿透用 frp；业务级 API 网关用 APISIX/Envoy。

## 自动化注册

- **浏览器基座**：patchright、nodriver、undetected-chromedriver、botasaurus、pydoll、zendriver、SeleniumBase、Scrapling。
- **反检测/指纹**：CloakBrowser、camoufox、ShardBrowser、ManyFaces、puppeteer-with-fingerprints、BotD。
- **接码/临时邮箱**：httpsms、textbee、NortixMail、temp-mail-console、otpkit、FastRecvSMS、Mail.tm 客户端、5sim/sms-activate 客户端。
- **验证码**：ddddocr、nopecha、Turnstile-Solver、cfsolve、captcha_trainer、PyPasser、2captcha SDK。
- **站点专用注册机**：any-auto-register、outlook-auto-register、grok-register、gptGrok2api、Auto-Gmail-Creator、CPA-Codex-Manager 等。
- **代理池**：proxy_pool、ProxyPool、haipproxy、Resin、mubeng、requests-ip-rotator、IPv6 池。
- **选型规则**：先立出口 IP 与身份隔离，再选浏览器或协议路线；风控重优先浏览器+指纹，纯协议优先抓包逆向；验证码优先本地 OCR，复杂挑战用求解器/打码平台；所有产物统一入账号池并去重。

## 验证与回滚

- 每个仓库至少记录：来源 URL、采集时间、能力、用法、限制、验证状态。
- 验证状态只允许：`已实测验证`、`文档/源码分析`、`元数据可用`、`不可访问或采集失败`。
- 安装/运行前先创建快照或容器；保留原文件与日志。
- 失败时记录命令、退出码、首个关键报错、已试方法、下一步；同一方法最多 3 次，随后换路。
- 不把 404、归档、仅 README 的项目写成“已掌握”。

## 数据来源与索引

- 主清单：`repo-hunt/README.md`（422 个唯一仓库）。
- 去重清单：`repo-hunt/state/repos.json`。
- 知识卡片：`repo-hunt/knowledge/`（按批次与仓库分文件）。
- 覆盖率：`repo-hunt/reports/coverage.md`。
- 状态账本：`repo-hunt/task-state.jsonl`。
- 采集脚本：`scripts/repo_harness.py`；校验脚本：`scripts/validate_skill.py`、`scripts/check_coverage.py`。

## 维护规则

- 新增仓库先规范化 `owner/repo` 去重，再写卡片与索引。
- 404/归档仓库保留记录，不删除；标注不可访问。
- 许可证与限制必须写进卡片；不把“能下载”当成“可商用”。
- 任何安装/实测都要有命令与输出；没有实测就写“文档/源码分析”。
- 本技能只提供工具选型与验证方法；具体目标 must 是用户自有或明确授权的测试环境。