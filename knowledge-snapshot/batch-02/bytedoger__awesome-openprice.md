# bytedoger/awesome-openprice

- 来源 URL: https://github.com/bytedoger/awesome-openprice
- 采集方式: web_fetch https://raw.githubusercontent.com/bytedoger/awesome-openprice/HEAD/README.md (HTTP 200)
- 采集时间: 2026-12-04T07:48:07+08:00
- 能力: OpenPrice 开源 AI 订阅比价与 API 中转站价格聚合平台（Next.js16/React19/TS/Tailwind/MUI，Cloudflare Workers+R2，Supabase，Python 采集）；聚合 Gemini/ChatGPT/Claude/Grok/Cursor/Kiro 全网卡网底价、App Store 各区官方价、API 中转站倍率/缓存命中率/首 Token 延迟；商家免开发接入（链动小铺/云猫/独角数卡/二次元发卡）+ JSON-LD 规范。
- 用法要点: 环境 Node>=20.9、pnpm/npm、Python>=3.8；`git clone` → `pnpm install` → `pnpm setup:local`（本地 Supabase，端口 55421）或配置已有 Supabase（先应用 `supabase/public_schema.sql`+`migrations/`）→ `pnpm dev` → `http://localhost:3000`。
- 限制: 自定义许可（禁商业运营/竞品化/滥用品牌数据）；仅价格聚合不参与交易；需 Supabase/Cloudflare 配置。
- 验证状态: ok（README 抓取成功，HTTP 200）