---
title: '[全球]Sybil免费期已结束：只剩$10起预付额度'
url: sybil-free-inference-until-2027
category: ai
link: https://sybil.com/pricing
domain: sybil.com
brand: Sybil
value: '免费期已于 2027-01-02 01:00（北京）结束'
value_num: 0
cost: 免费试用
value_tier: mid
utility: false
backlogged: false
highlight: '官方定价页写明：到 2027-01-01 09:00 太平洋时间（北京 2027-01-02 01:00）为止，所有模型在 chat 和 API 里都免费，之后没有免费档；模型目录里 100 多款开放权重模型，多数处于 Checkpointed 休眠、第一个请求唤醒'
regions: '[全球] sybil.com，邮箱或 Google 注册；运营方 Manifold Labs, Inc.（美国）'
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
end: '2027-01-02'
end_time: '01:00'
conditions: '促销期到 2027-01-01 09:00 太平洋时间为止，期间所有模型在 chat 和 API 都免费，请求仍然计入 Usage 页但不扣费、不消耗额度；促销期结束后必须订阅或买额度才有用量，官方明确「there is no free plan」；付费档 Starter $20/月（含 $60 用量、每周最多用 $20）、Pro $100/月（含 $400 用量）等；模型按状态分 Live（立即应答）、Checkpointed（休眠，首个请求唤醒，通常几秒）、On demand（首个请求要等几分钟）、Coming soon（未开放）；API 走 OpenAI 兼容端点 api.hub.sybil.com/v1，模型 ID 从 GET /v1/models 取；**注册是否需要绑卡未核实**——官方文档只写「用邮箱或 Google 注册」，注册页两次打不开，没实测。'
steps:
- 到活动页用邮箱或 Google 注册（是否需要绑卡未核实）
- 在 API keys 页建 key（完整 key 只显示一次）
- 客户端 base_url 指向 https://api.hub.sybil.com/v1，model 用 GET /v1/models 里的 ID
- 促销期内直接调用，Usage 页能看用量但不扣费
- 2027-01-01 09:00 PT 之后要订阅或买额度才能继续用
risk: '这是限时促销，不是免费档：2027-01-01 09:00 PT（北京 01-02 01:00）之后必须付费，官方写明没有免费 plan；**官方 Billing 文档明确「Requests that are not paid for may be stored while the free promotion runs」——促销期内的请求可能被保存，别传隐私数据、公司代码或客户资料**；注册是否需要绑卡我没能核实，别按「免绑卡」预期；目录里多数模型是 Checkpointed 休眠态，首个请求要等唤醒；休眠模型与按需模型的首请求延迟可能几分钟；条款方是 Manifold Labs, Inc.，条款页未写州名。'
source_url: https://sybil.com/pricing
source: 'Sybil 官方定价页 sybil.com/pricing（2027-01-02 复核：「There is no free plan」「Plans are not on sale right now」、预付额度 $10 起、未用额度 14 天内可退、Ten Door Calendar 折扣 1 月 31 日前领取）｜2026-12-24 实读：「Usage is free until January 1, 2027 at 9:00 AM Pacific Time. From then, a plan or credits pay for usage; there is no free plan.」；官方文档 docs.sybil.com/guides/billing 同日实读：「Inference is free until January 1, 2027. Requests need an API key, but no credits are charged and no plan allowance is used.」「Data: Requests that are not paid for may be stored while the free promotion runs.」；条款 sybil.com/terms：「Starting January 1, 2027 at 9:00 AM Pacific Time, use of the Service is paid. Before then, usage is free as a promotion. There is no free plan after billing starts.」「an agreement between you and Manifold Labs, Inc.」；Getting Started 文档写「Sign up with email or Google」，未提绑卡；Models 页同日实读列出 119 行模型条目（19 Live / 95 Checkpointed / 2 On demand / 3 Coming soon）。条款页未见州名，Jun 口述为德州。'
last_verified: '2027-01-02'
verified: true
draft: false
meta_desc: 'Sybil 全部开放模型免费到 2027-01-01 09:00 PT（北京 01-02 01:00），之后没有免费档；促销期请求可能被保存，勿传隐私与公司数据；注册是否绑卡未核实。'
title_en: 'Sybil: free period ended, prepaid credits from $10'
value_en: 'Free period ended 2027-01-02 01:00 Beijing time'
highlight_en: 'The pricing page now says there is no free plan and that plans are not on sale right now; the catalog holds over a hundred open-weight models, most of them checkpointed so the first request wakes them'
regions_en: '[Global] sybil.com, sign up with email or Google; operated by Manifold Labs, Inc. of the United States'
conditions_en: 'The promotion runs until 2027-01-01 09:00 Pacific, with every model free in chat and from the API while requests still show on the Usage page without being charged; after that a plan or credits are required and the terms say there is no free plan; paid plans start at Starter $20 a month with $60 of usage and Pro $100 a month with $400; models are marked Live, Checkpointed (asleep, woken by the first request), On demand (first request may take minutes) or Coming soon; the API is OpenAI-compatible at api.hub.sybil.com/v1 with model ids from GET /v1/models; whether signup needs a card is unverified, since the docs only say to sign up with email or Google and the signup page would not load.'
risk_en: 'This is a limited promotion rather than a free tier: after 2027-01-01 09:00 Pacific you must pay, and the terms say there is no free plan; the Billing docs state that requests which are not paid for may be stored while the free promotion runs, so keep private data, company code and customer material out; whether signup needs a card is unverified, so do not assume no card is needed; most catalog models are checkpointed and wake on the first request, and on-demand models may take minutes; the counterparty is Manifold Labs, Inc., and the terms do not name a state.'
body_en: 'Sybil serves open-weight models behind one OpenAI-compatible API, and its pricing page makes the current offer plain: usage is free until January 1, 2027 at 9:00 AM Pacific Time, and from then a plan or credits pay for usage, with no free plan. While the promotion runs every model is free in chat and from the API, and requests still appear on the Usage page so you can see what you would have spent. Two cautions matter more than the price. The Billing documentation says requests that are not paid for may be stored while the free promotion runs, so this is not a place for private data or company code. And whether signup requires a card is unverified: the docs only describe signing up with email or Google, and the signup page would not load for checking. The catalog itself is large, with over a hundred open-weight models, most of them checkpointed so the first request wakes them and on-demand ones taking minutes, which shapes what the free window is actually good for: experiments and batch work rather than latency-sensitive apps.'
steps_en:
- Sign up at the offer page with email or Google, with the card question unverified
- Create an API key on the API keys page, which shows the full key once
- Point your client at https://api.hub.sybil.com/v1 and use model ids from GET /v1/models
- Call the models during the promotion, watching the Usage page without being charged
- After 2027-01-01 09:00 Pacific, subscribe or buy credits to keep going
---
Sybil 的免费期已经结束：官方定价页 2027-01-02 复核时写明「There is no free plan」，并且「Plans are not on sale right now」——现在能买的只有预付额度，$10 起，按各模型 list price 逐次扣费；额度在账号存续期间不过期，未用掉的额度 14 天内可退。页面上还挂着一个 Ten Door Calendar 折扣，要求 1 月 31 日前登录领取。原来那条「免费到 2027-01-01 09:00 太平洋时间（北京 2027-01-02 01:00）」的促销期已过，本条目按已结束处理。

两件比价格更该注意的事。第一，官方 Billing 文档写明「未付费的请求在促销期内可能被保存」，所以隐私数据、公司代码、客户资料别往这里放。第二，注册是否需要绑卡我没能核实：文档只写用邮箱或 Google 注册，注册页两次都打不开，卡片上就按「未核实」标着，别按免绑卡预期。

目录本身很大，一百多款开放权重模型，其中绝大多数是 Checkpointed 休眠态、第一个请求唤醒，按需模型首请求要等几分钟——这决定了这段免费期适合试验和批处理，不适合对延迟敏感的应用。
