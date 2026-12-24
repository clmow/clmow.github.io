---
title: '[全球]Gainflow免费额度：每月1000积分'
url: gainflow-free-1000-credits
category: ai
link: https://gainflow.ai/pricing
domain: gainflow.ai
brand: Gainflow
value: '每月 1,000 免费积分（约 1,000 页抓取 / 500 次搜索 / 200 次品牌查询）'
value_num: 0
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: '每月 1,000 免费积分：抓取 1 积分/页、搜索 2 积分/次（每次最多 20 条结果）、品牌+KYB 查询 5 积分，等于约 1,000 页 / 500 次搜索 / 200 次品牌查询；注册不用绑卡，限 20 请求/分钟、4 并发，自带 MCP 连接器'
regions: '[全球] gainflow.ai，邮箱验证码 / Google / GitHub 注册，无地区限制'
kyc_level: none
identity_requirement: email
residency_requirement: none
phone_requirement: none
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: '官方 FAQ 写免费额度是每个个人账号每月 1,000 积分，自动刷新、不结转，注册不需要绑卡；免费档限 20 请求/分钟、4 并发；免费档展示 Logo CDN 图片必须在公开页面挂「Logos by Gainflow」链接。'
steps:
- 在 gainflow.ai 或控制台注册（邮箱验证码、Google 或 GitHub），账号直接带每月 1,000 积分
- 在 API keys 页创建 gf_live_ 开头的 key，只显示一次，存进环境变量，别贴进聊天或前端代码
- 走 REST（api.gainflow.ai/v1/scrape、/v1/search）或 MCP（mcp.gainflow.ai/mcp）接进 Claude、ChatGPT、Claude Code
- 每次响应看 meta.credits_used 核对扣分，额度每月自动刷新，用超了买一次性积分包（不过期、可叠加）
risk: '免费档没有零数据保留：zdr:true 在 Free、Starter、Growth 上一律返回 403，只有 Scale（$299/月）及以上能用；请求结果默认留 30 天，页面缓存 24 小时、搜索缓存 15 分钟、品牌档案 30 天，要现取就传 max_age_sec: 0；官方隐私政策写明不对请求与结果做模型训练，但页面内容会经 OpenRouter、Langfuse 与 Gemini 做抽取和监控规则；多开免费账号绕过额度是条款明令禁止的；免费档展示 Logo CDN 图片必须挂链接；1,000 积分的口径有出入——FAQ 写每个个人账号，文档页写 every account，公司/团队账号是否同样免费没写明。'
source_url: https://gainflow.ai/pricing
source: 'Gainflow 官方定价页 gainflow.ai/pricing（2026-12-24 实读，cache-busted）：「Every account gets 1,000 free credits a month. Most requests cost one credit. Search costs 2, a more complex page 2, and a brand lookup 5 credits, KYB audit included.」「Free $0 … No card needed … 1,000 credits a month … 1,000 pages, 500 searches or 200 brand lookups … 20 requests a minute … 4 at a time … 100,000 logo CDN requests a month, with attribution」「Scale … Zero data retention (ZDR)」「Yes. Every personal account includes 1,000 free credits a month, refreshed monthly. … Monthly allowances refresh each cycle instead of rolling over, while one-time packs never expire and stack on any plan.」；文档 docs.gainflow.ai（同日实读）：「Live web data for builders and AI agents, through a REST API, SDKs and an MCP connector.」「MCP server https://mcp.gainflow.ai/mcp」「Every account gets 1,000 free credits a month. No card needed.」；quickstart docs.gainflow.ai/quickstart（同日实读）：「Your account gets 1,000 free credits a month without a card.」「Keys start with gf_live_ and are shown only once. Never paste the key into chat.」；docs.gainflow.ai/freshness-and-zdr（同日实读）：「Zero Data Retention (zdr: true) is available on Scale and Enterprise plans (and on accounts configured with always-on ZDR). Requests with zdr: true on Free, Starter or Growth return 403 FORBIDDEN.」「the request is never cached or written to storage (including the 30-day request result history)」「Set max_age_sec to 0 when you need the page as it is right now.」；隐私政策 gainflow.ai/privacy（Last updated December 22, 2026）：「We do not sell personal data, do not use it for advertising and do not train AI models on your requests or results.」「Stored request results 30 days. Never stored for zero data retention requests on the Scale plan」「Operated by Jeremiasz Jaworski … Gainflow runs on servers in the United States」；条款 gainflow.ai/terms（Last updated December 14, 2026）：「Do not work around rate limits or credit limits, for example with several free accounts.」「On the free plan, a site or app that displays them must show a visible link to gainflow.ai on a public page」。'
last_verified: '2026-12-24'
verified: true
draft: false
meta_desc: 'Gainflow免费档每月1000积分，抓取1积分/页、搜索2积分/次，约合500次搜索，注册不绑卡，自带MCP连接器；免费档没有零数据保留，结果默认存30天。'
meta_desc_en: 'Gainflow free plan: 1,000 credits a month, about 500 searches or 1,000 pages, no card, MCP included; no zero data retention on free, results kept 30 days.'
title_en: '[Global] Gainflow free: 1,000 credits a month'
value_en: '1,000 free credits a month, roughly 1,000 pages, 500 searches or 200 brand lookups'
highlight_en: '1,000 free credits a month, with a page at 1 credit, a search at 2 credits for up to 20 results and a brand plus KYB lookup at 5, so about 1,000 pages, 500 searches or 200 brand lookups; no card at signup, 20 requests a minute, 4 at a time, and an MCP connector included'
regions_en: '[Global] gainflow.ai, signing up by email code, Google or GitHub, with no regional restriction'
conditions_en: 'The official FAQ says the free allowance is 1,000 credits a month for every personal account, refreshed monthly and not rolled over, with no card needed; the free plan allows 20 requests a minute and 4 at a time; showing Logo CDN images on the free plan requires a visible Logos by Gainflow link on a public page.'
risk_en: 'The free plan has no zero data retention: zdr: true returns 403 on Free, Starter and Growth and only works on Scale at $299 a month or above; results are stored 30 days by default, with pages cached 24 hours, searches 15 minutes and brand profiles 30 days, and max_age_sec: 0 forces a live fetch; the privacy policy says requests and results are not used to train models, but page content passes through OpenRouter, Langfuse and Gemini for extraction and monitor rules; the terms forbid extra free accounts to get around limits; free-plan logo images need the attribution link; and the allowance wording differs, since the FAQ says every personal account while the docs say every account, leaving team accounts unstated.'
body_en: 'Gainflow is a web data API for agents, reached over REST, SDKs or an MCP connector, and every account starts with 1,000 free credits a month and no card. The pricing is per request rather than per month: a page or PDF costs 1 credit, a heavier page 2, a web search 2 for up to 20 results, and a brand lookup with a KYB check 5, which works out to about 1,000 pages, 500 searches or 200 brand lookups. The free plan runs at 20 requests a minute and 4 at a time, and MCP calls draw on the same credits, so a Claude or ChatGPT connection can use the allowance directly. The catch is retention: zero data retention is a Scale feature, and sending zdr: true on the free plan returns 403, so results sit in the 30-day history and pages come from a 24-hour cache unless a request asks for a live fetch. The privacy policy states that requests and results are not used to train models. Credits refresh each month and do not roll over, and one-time packs never expire.'
steps_en:
- Sign up at gainflow.ai or the console with an email code, Google or GitHub, and the account starts with 1,000 credits a month
- Create a key on the API keys page, save the gf_live_ value to an environment variable since it is shown once, and keep it out of chat and client code
- Call REST at api.gainflow.ai/v1/scrape or /v1/search, or connect the MCP server at mcp.gainflow.ai/mcp to Claude, ChatGPT or Claude Code
- Check meta.credits_used in each response, let the allowance refresh monthly, and buy one-time packs if a month runs hot
---
Gainflow 是给 agent 用的网页数据 API，走 REST、SDK 或 MCP 连接器，每个账号每月自带 1,000 免费积分，注册不绑卡。计费按请求算：抓一页或一个 PDF 1 积分，复杂页面 2 积分，网页搜索 2 积分（每次最多 20 条结果），品牌加 KYB 查询 5 积分——折下来约 1,000 页、500 次搜索或 200 次品牌查询。免费档限 20 请求/分钟、4 并发，MCP 调用同样扣这份积分，接进 Claude 或 ChatGPT 就能直接用。

要留意的是留存：零数据保留是 Scale 档的功能，免费档传 zdr: true 直接 403，结果会进 30 天历史，页面默认读 24 小时缓存（要现取就传 max_age_sec: 0）。官方隐私政策写明不对请求和结果做模型训练。积分每月刷新、不结转，一次性积分包不过期、可叠加。
