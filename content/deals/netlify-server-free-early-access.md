---
title: '[全球]Netlify Server：2026-12-16 前创建的账号仍免费'
url: netlify-server-free-early-access
category: cloud
link: https://www.netlify.com/blog/introducing-netlify-server/
domain: netlify.com
brand: Netlify
value: '免费仅限 2026-12-16 前创建的账号'
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: '官方 2026-12-08 公告：Netlify Server 已公布定价，2026-12-16 起新建的账号按「预留内存 GB-小时 + 活跃 CPU」计费；此前创建的账号仍在 Early Access 免费期内。'
regions: '[全球] Netlify（credit制Free/Personal/Pro与Enterprise），本地需CLI 27.17.0+，无需信用卡'
kyc_level: none
start: '2026-11-10'
end: ''
conditions: '免费只对 2026-12-16 之前创建的账号有效，之后新建账号按预留内存 GB-小时 + 活跃 CPU vCPU-小时计费；Free 与 Personal 1 实例、其他 3 实例；空闲即缩容、冷启动需等待；带宽、函数调用、请求数照常计费；API 与行为可能随时调整；需 Netlify CLI 27.17.0+ 或 netlify init。'
steps:
- 在 Netlify 站点上创建或打开一个项目，确认使用 credit 制套餐
- 本地升级到 Netlify CLI 27.17.0 以上，在项目里 netlify init 拉取最新 agent skills
- 写好 server 入口（Node 长驻进程，可直接跑现有 Express / Hono / Fastify / Koa 应用）并随项目部署
- 用 WebSocket 或 SSE 验证长连接与空闲缩容行为，在项目 Server 页面看实例与内存/CPU 用量
risk: '【已复核】2026-12-31：官方页条款已变，本页按现值改写；免费有明确期限：GA 后按常驻内存与 CPU 计费，常跑的后端很容易出账单；Free 档只有 1 实例且空闲 5 分钟即缩容，首请求要等冷启动；代码与数据库状态需放 Netlify Database / Blobs，否则实例被替换会丢；Early Access 期间接口与限制可能改动。'
source_url: https://www.netlify.com/changelog/2026-11-10-netlify-server-early-access/
source: Netlify 官方发布博客（Introducing Netlify Server）与 2026-11-10 的 Early Access changelog、docs.netlify.com/build/server 定价与限制段（2026-11-20 读取，均写明 Early Access 期间免费）
last_verified: '2026-12-31'
verified: true
draft: false
title_en: 'Netlify Server: free for accounts created before 16 December 2026'
value_en: 'Free only for accounts created before 16 December 2026'
highlight_en: 'Netlify announced Netlify Server pricing on 8 December 2026: accounts created on or after 16 December 2026 are billed on reserved memory GB-hours plus active CPU, while accounts created earlier stay free during early access.'
regions_en: '[Global] Netlify''s credit-based Free, Personal and Pro plans plus credit-enabled Enterprise; Netlify CLI 27.17.0+ locally, no card'
conditions_en: 'Free only for accounts created before 16 December 2026; accounts created after that bill reserved memory GB-hours plus active CPU vCPU-hours; Free and Personal get one instance, others three; idle scaling needs a cold start; bandwidth, function calls and requests still bill; APIs and behaviour may change; Netlify CLI 27.17.0+ or netlify init is needed.'
risk_en: '[Rechecked] 2026-12-31: the official page terms changed and this page now follows them; Free has a hard end: after GA you pay for resident memory and CPU, and an always-on backend can generate a bill quickly; the free plan has one instance and scales to zero after five idle minutes, so first requests wait on a cold start; state must live in Netlify Database or Blobs or it is lost when an instance is replaced; APIs and limits can change during Early Access.'
body_en: 'Netlify launched Netlify Server in early access on 10 November 2026, running a backend as a long-lived Node.js process with native WebSockets and Server-Sent Events, in-memory pools and caches, one instance serving many requests concurrently, scaling to zero five minutes after going idle and waking on the next request. It was free during early access. Rechecked 31 December 2026: Netlify announced pricing on 8 December 2026, and accounts created on or after 16 December 2026 are billed on reserved memory and active CPU.'
steps_en:
- Create or open a project on Netlify and confirm it is on a credit-based plan
- Upgrade to Netlify CLI 27.17.0 or later and run netlify init in the project to pull the latest agent skills
- Write the server entry as a long-lived Node process (an existing Express, Hono, Fastify or Koa app works as-is) and deploy it with the project
- Verify long connections and idle scale-down over WebSocket or SSE, and watch instance, memory and CPU usage on the project's Server page
source_en: Netlify's official Introducing Netlify Server post, the 2026-11-10 Early Access changelog and the docs.netlify.com/build/server pricing and limits sections (read 2026-11-20; all state it is free during Early Access)
meta_desc: 'Netlify Server 已公布定价：2026-12-16 起新建账号按预留内存与活跃 CPU 计费，此前创建的账号仍在 Early Access 免费期。'
meta_desc_en: 'Netlify Server pricing landed: accounts created on or after 16 December 2026 pay reserved memory plus active CPU, earlier accounts stay free in early access.'
---
Netlify 2026-11-10上线Netlify Server（Early Access）：把后端跑成长驻Node.js进程，天然支持WebSocket与Server-Sent Events、内存连接池与缓存、单实例并发处理大量请求，空闲5分钟后自动缩容到0再由请求唤醒。官方明确「Early Access期间免费」，credit制Free与Personal可开1个实例，其他付费与Enterprise（开启credit）可到3个。既有Express/Hono/Fastify/Koa应用可原样部署；Agent循环可在一个进程里跑很久、状态留在内存、用WebSocket把进度推给页面。 2026-12-31 复核：Netlify 2026-12-08 公布 Netlify Server 定价，2026-12-16 起新建的账号开始按预留内存与活跃 CPU 计费，此前创建的账号仍在 Early Access 免费期内。
