# amdelulu/paypal-account-lock-verification-bypass-via-verify-options-logic-flaw

- 来源 URL: https://github.com/amdelulu/paypal-account-lock-verification-bypass-via-verify-options-logic-flaw
- 采集方式: web_fetch https://raw.githubusercontent.com/amdelulu/paypal-account-lock-verification-bypass-via-verify-options-logic-flaw/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: PayPal 账户恢复 "Verify Options" 页的逻辑缺陷（Broken Authentication / 状态与访问控制不当）PoC 文档。/authflow/password-recovery/ 端点允许任意次数重发验证码、切换验证方式而不重新校验安全上下文、多次跨方式失败后不锁定/不限流，形成竞态：攻击者用其控制的单一方式（如 email）刷掉/移除其余方式（SMS），迫使系统只留其可用方式，实现 ATO；过度尝试也可能导致账户永久锁定（DoS）。
- 用法要点: 文档为叙述式 PoC（非工具）：触发锁定→拦截邮件→在 /verify_options 对 SMS 多次失败致其被临时禁用→仅剩 Email→提交 Email 码完成验证→重置密码/密保/设备。作者称已提交 HackerOne 后被 patched 并获赏。
- 限制: 结果不确定（可能 ATO 也可能永久锁定）；文档自相矛盾（既称 PATCHED 又称未修复）；仅供防御/负责任披露；对不属于自己的账户测试违法。
- 验证状态: ok（README 完整抓取）