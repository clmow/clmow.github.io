---
title: '[全球]SambaNova Cloud免费档：每模型每天20万token，免绑卡'
url: sambanova-cloud-free-tier
category: ai
link: https://docs.sambanova.ai/docs/en/models/rate-limits
domain: sambanova.ai
brand: SambaNova
value: '免费档：每模型 20 RPM / 20 RPD / 每天 20 万 token，免绑卡'
value_num: 0
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: '官方 rate limits 页写明：账号不绑支付方式就是 Free Tier，每个模型 20 RPM、20 RPD、每天 200,000 token；目前只有 gpt-oss-120b 和 gemma-4-31B-it 两个模型，都标 Preview'
regions: '[全球] SambaCloud 云端 API，注册即可；不用绑卡，绑了卡就变 Developer Tier'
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
conditions: '不绑支付方式 = Free Tier，绑卡 = Developer Tier（60 RPM / 12,000 RPD，全模型合计每天 2,000 万 token）；免费档的限额按每个模型算，不是整个账号合计；TPD（每天 token 数）只有免费档有这一项；所有 SambaCloud 模型都标 Preview，官方写明只供评估与开发试验、不应用于生产，容量有限且可能随时被移除。'
steps:
- 到 cloud.sambanova.ai 注册账号，不绑支付方式（绑了就进 Developer Tier）
- 在模型列表里选 gpt-oss-120b 或 gemma-4-31B-it
- 用免费档的 key 调 API，注意每个模型每天只有 20 次请求、20 万 token
- 响应头里的 x-ratelimit-remaining-requests 和 -day 看当天还剩多少
risk: '两个模型都标 Preview，官方原话是仅供评估与开发试验、不应用于生产、容量有限且可能随时被移除；免费档每个模型每天只有 20 次请求（20 RPD），跑一个 agent 任务就可能一天用完；TPD 20 万 token 也是按模型算；一旦绑卡就变 Developer Tier，开始按量计费；要更高额度只能联系销售。'
source_url: https://docs.sambanova.ai/docs/en/models/rate-limits
source: 'SambaNova 官方文档「SambaNova model rate limits」（docs.sambanova.ai/docs/en/models/rate-limits，2026-12-24 实读，cache-busted）原文：「Free Tier: Applied when there is no payment method linked with your account」「Developer Tier: Applied when a payment method is linked with your account」「Developer Tier accounts are limited to 20M tokens per day across all models」；免费档表格 gpt-oss-120b 与 gemma-4-31B-it 各 20 RPM / 20 RPD / 200000 TPD，Developer 档同为这两个模型 60 RPM / 12000 RPD；「All SambaCloud models are Preview models: they are intended for evaluation purposes and developer experimentation only, and should not be used in production environments. These models have limited capacity and may be removed at short notice.」'
last_verified: '2026-12-24'
verified: true
draft: false
meta_desc: 'SambaNova Cloud 免费档：不绑卡即得，每个模型 20 RPM / 20 RPD / 每天 20 万 token；当前只有 gpt-oss-120b 与 gemma-4-31B-it，均标 Preview，可能随时下架。'
title_en: 'SambaNova Cloud free tier: 200k tokens/day, no card'
value_en: 'Free tier: 20 RPM, 20 RPD and 200,000 tokens a day per model, no card'
highlight_en: 'The official rate limits page states that an account with no payment method is on the Free Tier, at 20 RPM, 20 RPD and 200,000 tokens a day per model; only gpt-oss-120b and gemma-4-31B-it are listed, both marked Preview'
regions_en: '[Global] The SambaCloud API, sign up and go; no card needed, and adding one moves you to the Developer Tier'
conditions_en: 'No payment method means the Free Tier, while a linked card means the Developer Tier at 60 RPM, 12,000 RPD and 20 million tokens a day across all models; the free limits apply per model rather than per account; tokens per day is a Free Tier metric; every SambaCloud model is marked Preview, and the docs say they are for evaluation and developer experimentation only, not production, with limited capacity and possible removal at short notice.'
risk_en: 'Both models are Preview: the docs say evaluation and experimentation only, not production, with limited capacity and possible removal at short notice; the free tier allows 20 requests a day per model, so one agent run can use up a day; the 200,000-token daily cap is also per model; linking a card switches you to the Developer Tier and starts metered billing; higher limits mean contacting sales.'
body_en: 'SambaNova Cloud splits access by whether a payment method is attached: an account with none is on the Free Tier, and one with a card is on the Developer Tier. The official rate limits page gives the free numbers per model rather than per account, at 20 requests a minute, 20 requests a day and 200,000 tokens a day, against 60 RPM, 12,000 RPD and 20 million tokens a day for the Developer Tier across all models. Only two models are listed, gpt-oss-120b and gemma-4-31B-it, and both carry the Preview label, which the docs define as evaluation and developer experimentation only, not for production, with limited capacity that may be removed at short notice. The daily ceiling is the number that matters in practice: twenty requests is one short agent run, so treat this as a way to test the API without a card rather than a working allowance.'
steps_en:
- Sign up at cloud.sambanova.ai without linking a payment method, since a card moves you to the Developer Tier
- Pick gpt-oss-120b or gemma-4-31B-it from the model list
- Call the API with the free key, remembering 20 requests and 200,000 tokens a day per model
- Watch x-ratelimit-remaining-requests and -day in the response headers for what is left
---
SambaNova Cloud 按有没有绑支付方式来分档：没绑卡就是 Free Tier，绑了卡就是 Developer Tier。官方 rate limits 页给的免费额度是按每个模型算的，不是整个账号合计——每分钟 20 次请求、每天 20 次请求、每天 20 万 token；Developer 档则是 60 RPM、12,000 RPD，全模型合计每天 2,000 万 token。

目前只列了两个模型，gpt-oss-120b 和 gemma-4-31B-it，都挂着 Preview 标签。官方对 Preview 的定义是仅供评估与开发试验、不用于生产，容量有限，可能随时被移除。真正卡人的是那个「每天 20 次请求」：跑一个稍长一点的 agent 任务就没了，所以更适合拿来不绑卡试通 API，而不是当日常额度用。
