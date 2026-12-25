---
title: '[全球]Gonka Broker免费档：每月至少100万token'
url: gonka-broker-free-monthly-tokens
category: ai
link: https://gonkabroker.com/free-llm-api/
domain: gonkabroker.com
brand: Gonka Broker
value: '每自然月至少 100 万 token（按最贵模型计，便宜模型更多）'
value_num: 0
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: '每个账号每自然月至少 100 万 token，任意模型通用、不用绑卡；额度按最贵模型折算，DeepSeek V4 Flash 与 GLM-5.3-Flash 约 120 万、BGE-M3 约 600 万；要短信验证手机号，一号一次'
regions: '[全球] gonkabroker.com，邮箱或 Google 注册，需短信验证手机号（不接受 VoIP 与落地线）'
kyc_level: none
identity_requirement: phone
residency_requirement: none
phone_requirement: any_number
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: '每个自然月发放一次、1 号重置、不累积，未用完的当月清零；额度按最贵模型的单价折算成 token 数，所以便宜模型能跑更多；不绑卡，但要短信验证一个手机号，一个号码只能领一次，VoIP 与落地线号码不接受；充值后免费额度仍然先用。'
steps:
- 在 gonkabroker.com 注册（邮箱或 Google），创建 gnk-prx- 开头的 key
- 在 App 或设置里用短信验证手机号，额度随即到账
- 把任意 OpenAI SDK 的 base_url 指向 https://proxy.gonkabroker.com/v1
- 每月 1 号额度自动续上，没用完的不结转
risk: '手机验证是硬门槛：一个号码只能领一次，VoIP 与落地线不收，验证只用于确认真人；额度按最贵模型折算，挑便宜模型才跑得多；每月清零不累积；免费额度虽然先用，但充值后的余额不会退。'
source_url: https://gonkabroker.com/free-llm-api/
source: 'Gonka Broker 官方页 gonkabroker.com/free-llm-api/（2026-12-25 实读，cache-busted）：「Every Gonka Broker account includes a monthly free tier: at least 1M tokens of any model in the catalog. No credit card」「The free tier is granted again on the 1st of every calendar month … unused tokens expire, fresh ones arrive.」「The tier is sized as 1M tokens of the most expensive model we serve, so 1M is the floor, and cheaper models yield more.」模型表：MiniMax M2 ~1M、DeepSeek V4 Flash ~1.2M、GLM-5.3-Flash ~1.2M、BGE-M3 ~6M；文档 docs.gonkabroker.com/guides/billing-and-deposits/（同日实读）：「The free tier is tied to a verified mobile phone number … One free tier per number; VoIP and landline numbers are not accepted.」「renewed at the start of each calendar month」「Free funds are always spent before your paid deposits」。'
last_verified: '2026-12-25'
verified: true
draft: false
meta_desc: 'Gonka Broker 每个账号每自然月至少 100 万 token，任意模型通用、不用绑卡；按最贵模型折算，DeepSeek V4 Flash 约 120 万、BGE-M3 约 600 万；需短信验证手机号，一号一次。'
meta_desc_en: 'Gonka Broker gives every account at least 1M tokens a month on any model with no card, about 1.2M on DeepSeek V4 Flash and 6M on BGE-M3, after SMS phone verification, one per number.'
title_en: '[Global] Gonka Broker free: 1M tokens a month'
value_en: 'At least 1M tokens a month on any model, more on cheaper ones'
highlight_en: 'Every account gets at least 1M tokens a month on any model with no card, sized at the most expensive model so DeepSeek V4 Flash and GLM-5.3-Flash run about 1.2M and BGE-M3 about 6M; it needs an SMS-verified mobile number, one per number'
regions_en: '[Global] gonkabroker.com, signing up by email or Google with an SMS-verified mobile number; VoIP and landline numbers are refused'
conditions_en: 'The grant is issued once a calendar month, renews on the 1st, does not accumulate and the unused part expires; it is sized as 1M tokens of the most expensive model, so cheaper models yield more; no card is needed but one mobile number must pass SMS verification, one grant per number, with VoIP and landline numbers refused; free funds are spent before paid deposits.'
risk_en: 'Phone verification is a hard gate: one grant per number, VoIP and landline refused, and the number is used only to confirm a person; the allowance is sized at the priciest model so the cheaper the model the further it goes; it expires each month rather than accumulating; free funds are spent first, but money you top up is not refunded.'
body_en: 'Gonka Broker resells open-model inference and gives every account at least 1M tokens a month with no card. The grant is sized as 1M tokens of the most expensive model in the catalog, which means cheaper models stretch further: DeepSeek V4 Flash and GLM-5.3-Flash run about 1.2M tokens, BGE-M3 about 6M, and MiniMax M2 about 1M. It renews on the first of each calendar month and the unused part expires, so there is no reason to save it. The gate is a phone number: one SMS-verified mobile per grant, VoIP and landline numbers refused, used only to confirm a person. The endpoint is OpenAI-compatible at proxy.gonkabroker.com/v1, so any SDK works, and free funds are always spent before a paid balance.'
steps_en:
- Sign up at gonkabroker.com with email or Google and create a gnk-prx- key
- Verify a mobile number by SMS in the app or settings, and the grant arrives
- Point any OpenAI SDK at https://proxy.gonkabroker.com/v1
- The grant renews on the 1st of each month, and the unused part does not carry over
---
Gonka Broker 做开源模型推理转售，每个账号每月至少 100 万 token，不用绑卡。额度是按最贵模型折算的，所以便宜模型能跑更多：DeepSeek V4 Flash 和 GLM-5.3-Flash 约 120 万，BGE-M3 约 600 万，MiniMax M2 约 100 万。

额度每月 1 号重新发放，没用完的当月清零，没什么攒的必要。门槛是手机号：一个号码只能领一次，要短信验证，VoIP 和落地线不收。端点兼容 OpenAI（proxy.gonkabroker.com/v1），任何 SDK 都能接；充值后免费额度仍然先用。
