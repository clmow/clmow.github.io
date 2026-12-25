---
title: '[全球]Firecrawl免费档：每月1000积分'
url: firecrawl-free-1000-credits
category: ai
link: https://www.firecrawl.dev/pricing
domain: firecrawl.dev
brand: Firecrawl
value: '每月 1,000 免费积分（≈1,000 页抓取或 500 次搜索）'
value_num: 0
cost: 真正免费
value_tier: high
utility: false
backlogged: false
highlight: '官方免费档每月 1,000 credits，不绑卡：抓一页 1 credit、搜索一次 2 credits，等于 1,000 页抓取或 500 次搜索；2 并发、速率限制低，超出可 $5 加 2,500 credits'
regions: '[全球] firecrawl.dev，邮箱注册即可，不用绑卡'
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
conditions: '免费档每月 1,000 credits，2 并发、速率限制低；抓页面或 PDF 记 1 credit、搜索记 2 credits（1,000 页或 500 次搜索）；不需要信用卡；想加量按 $5 / 2,500 credits 买。'
steps:
- 在 firecrawl.dev 注册并生成 API key
- 调 /v1/scrape 抓页面、/v1/search 做搜索，或用官方 SDK
- 在控制台看 credits 余额，每月自动重置
- 超出就买加量包，或换更省的抓取方式
risk: '免费档只有 2 并发、速率限制低，批量任务会明显变慢；credits 按页面计，复杂页面可能多算；不绑卡的话额度用完直接失败，不会自动续；加量包的有效期以官方当前口径为准。'
source_url: https://www.firecrawl.dev/pricing
source: 'Firecrawl 官方定价页 firecrawl.dev/pricing（2026-12-25 实读，cache-busted）：「Free Plan … No cost, no card, no hassle.」「1,000 credits / month」「$0 /month」「500 searches or 1,000 pages scraped」「2 concurrent requests」「Low rate limits」「2,500 extra credits per $5」。'
last_verified: '2026-12-25'
verified: true
draft: false
meta_desc: 'Firecrawl 免费档每月 1,000 credits，抓一页 1 credit、搜索一次 2 credits，约合 1,000 页抓取或 500 次搜索，不用绑卡；2 并发、限速较低，超出可 $5 加 2,500 credits。'
meta_desc_en: 'Firecrawl gives 1,000 free credits a month, about 1,000 pages or 500 searches, with no card; the free plan runs 2 concurrent requests and you can buy 2,500 extra credits for $5.'
title_en: '[Global] Firecrawl free: 1,000 credits a month'
value_en: '1,000 free credits a month, about 1,000 pages scraped or 500 searches'
highlight_en: 'The official free plan gives 1,000 credits a month with no card, one credit per page and two per search, so about 1,000 pages or 500 searches, at 2 concurrent requests and low rate limits, with 2,500 extra credits per $5'
regions_en: '[Global] firecrawl.dev, signing up with an email address and no card'
conditions_en: 'The free plan carries 1,000 credits a month at 2 concurrent requests and low rate limits; a page or PDF costs one credit and a search two, so 1,000 pages or 500 searches; no credit card is needed; extra credits cost $5 for 2,500.'
risk_en: 'The free plan allows only 2 concurrent requests and low rate limits, so batch jobs slow down noticeably; credits are counted per page and complex pages can cost more; without a card the allowance simply fails when spent rather than renewing; check the current expiry on top-up packs.'
body_en: 'Firecrawl turns pages into clean Markdown for agents and keeps a free plan with 1,000 credits a month and no card. The accounting is simple: a page or PDF costs one credit, a search costs two, so the allowance is about 1,000 pages scraped or 500 searches. The free tier runs two concurrent requests with low rate limits, which is enough for a prototype or a daily job but not for a crawl across a site, and extra credits cost $5 per 2,500. The allowance resets each month, so the practical approach is to schedule work rather than burst it.'
steps_en:
- Sign up at firecrawl.dev and create an API key
- Call /v1/scrape for pages and /v1/search for search, or use the official SDKs
- Watch the credit balance in the console, which resets each month
- Buy a top-up pack when the allowance runs out, or trim the pages you fetch
---
Firecrawl 把网页转成干净的 Markdown 给 agent 用，免费档每月 1,000 credits，不用绑卡。计费很简单：抓一页或一个 PDF 算 1 credit，搜索一次算 2 credits，所以额度大约等于 1,000 页抓取或 500 次搜索。

免费档只有 2 并发、限速低，做原型或每天跑一次够用，整站爬就不行；要加量是 $5 买 2,500 credits。额度每月重置，所以更适合排程跑而不是一次性猛拉。
