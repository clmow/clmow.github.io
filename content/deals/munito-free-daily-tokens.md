---
title: '[全球]Munito免费档：指定模型每天100万token'
url: munito-free-daily-tokens
category: ai
link: https://docs.munito.ai/rate-limits
domain: munito.ai
brand: Munito
value: '免费档：4 个指定模型每天各 100 万 token，其他 chat 模型每天 400 万'
value_num: 0
cost: 真正免费
value_tier: high
utility: false
backlogged: false
highlight: '免费档按组织算：deepseek-v4.1-flash（1017/1214）、glm-5.3-flash、deepseek-v4-flash 每天各 100 万 token，其他 chat 模型每天 400 万；UTC 00:00 重置，单请求上下文上限 256k'
regions: '[全球] docs.munito.ai，欧洲（法国）团队的开源模型推理 API'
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
conditions: '免费档按组织计：deepseek-v4.1-flash-1017/1214、glm-5.3-flash、deepseek-v4-flash 每天各 1,000,000 token，其他 chat 模型每天 4,000,000 token；UTC 00:00（北京 08:00）重置；单请求 prompt+输出合计不超过 256,000 token；Abliterated 版无免费档。'
steps:
- 在 Munito 注册并创建 API key
- 用 OpenAI 兼容端点接进自己的工具或 SDK
- 优先跑四个 100 万 token/天的指定模型，其他模型额度更大
- 到 429 free_daily_limit_exceeded 就换模型或等 UTC 零点重置
risk: '免费档跑在空闲算力上、优先级低于付费流量，高峰期会 429 或 503；额度每天清零不累积，单个模型超限不影响其他模型；免费档请求的 prompt+输出合计上限 256k，超过直接 400；cache read 在日限额里按全量 token 计。'
source_url: https://docs.munito.ai/rate-limits
source: 'Munito AI 官方 rate limits 页 docs.munito.ai/rate-limits（2026-12-25 实读，cache-busted）：「The Free tier runs on spare capacity, at a lower priority than paid traffic.」「deepseek-ai/deepseek-v4.1-flash-1214, deepseek-ai/deepseek-v4.1-flash-1017, zai-org/glm-5.3-flash and deepseek-ai/deepseek-v4-flash: 1,000,000 tokens a day each.」「Each other chat model: 4,000,000 tokens a day.」「The limits reset at 00:00 UTC.」「A request can use up to 256,000 tokens, prompt and output together」「DeepSeek-V4.1-Flash-1017 Abliterated has no free tier … 403 with the code paid_tier_required」。'
last_verified: '2026-12-25'
verified: true
draft: false
meta_desc: 'Munito 免费档：deepseek-v4.1-flash、glm-5.3-flash、deepseek-v4-flash 每天各 100 万 token，其他 chat 模型每天 400 万，UTC 零点重置，单请求上下文上限 256k，免费档低优先级会 429。'
meta_desc_en: 'Munito free tier gives 1M tokens a day each on deepseek-v4.1-flash, glm-5.3-flash and deepseek-v4-flash, 4M on other chat models, resetting at 00:00 UTC with a 256K context cap.'
title_en: '[Global] Munito free: 1M tokens a day per model'
value_en: '1M tokens a day each on four designated models, 4M on other chat models'
highlight_en: 'The free tier is per organization: deepseek-v4.1-flash (1017 and 1214), glm-5.3-flash and deepseek-v4-flash get 1M tokens a day each, other chat models 4M, resetting at 00:00 UTC with a 256K cap per request'
regions_en: '[Global] docs.munito.ai, an open-model inference API from a French team'
conditions_en: 'The free tier is counted per organization: deepseek-v4.1-flash-1017 and -1214, glm-5.3-flash and deepseek-v4-flash get 1,000,000 tokens a day each and other chat models 4,000,000; limits reset at 00:00 UTC; one request can use at most 256,000 tokens of prompt and output together; the Abliterated build has no free tier.'
risk_en: 'The free tier runs on spare capacity below paid traffic and returns 429 or 503 at peak hours; allowances reset daily and do not accumulate, and one model hitting its cap leaves the others working; a free request is capped at 256K tokens of prompt plus output and gets a 400 beyond that; cache reads count in full against the daily cap.'
body_en: 'Munito is an open-model inference API run from France, and its free tier is unusually generous for chat work: 1,000,000 tokens a day each on deepseek-v4.1-flash-1017, deepseek-v4.1-flash-1214, glm-5.3-flash and deepseek-v4-flash, and 4,000,000 a day on every other chat model. The limits are counted per organization and reset at 00:00 UTC, so the practical trick is to spread work across models rather than burn one cap. A single request may use at most 256,000 tokens of prompt and output together even on models with longer context. The free tier runs on spare capacity below paid traffic, so peak hours return 429 or 503 and the request has to be retried; the Abliterated build of DeepSeek-V4.1-Flash-1017 is excluded and answers 403 on free.'
steps_en:
- Sign up with Munito and create an API key
- Point your tool or SDK at the OpenAI-compatible endpoint
- Prefer the four models with 1M tokens a day, and use other chat models for the larger 4M allowance
- On a 429 free_daily_limit_exceeded, switch model or wait for the 00:00 UTC reset
---
Munito 是法国团队做的开源模型推理 API，免费档对聊天类用途相当宽松：deepseek-v4.1-flash-1017/1214、glm-5.3-flash、deepseek-v4-flash 每天各 100 万 token，其他 chat 模型每天 400 万。额度按组织算、UTC 零点重置，所以实用的做法是把任务摊到不同模型上，而不是把一个额度烧穿。

单请求 prompt 加输出合计最多 256k token，模型上下文再长也按这个算。免费档跑在空闲算力上，优先级低于付费流量，高峰期会 429 或 503 要重试；Abliterated 版的 DeepSeek-V4.1-Flash-1017 不在免费档内，调用直接 403。
