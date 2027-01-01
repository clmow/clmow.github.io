---
title: '[全球]MegaSeek已停止新注册：现有账号每天仍1亿免费tokens（DeepSeek V4.1 Flash）'
url: megaseek-100m-tokens-daily
category: ai
link: https://megaseek.dev/
domain: megaseek.dev
brand: MegaSeek
value: 每天 1 亿 tokens（输入+输出共享，UTC 0 点重置）
value_num: 100
cost: 真正免费
value_tier: high
utility: true
backlogged: false
highlight: 官网 2027-01-01 起在 SIGN UP 下方写明「New sign-ups are closed right now」，新用户已经注册不了；已有账号的额度照旧——每天 1 亿 tokens，只算 DeepSeek V4.1 Flash（200K 上下文），base URL 换成 api.megaseek.dev/v1 就能接 Cline、Cursor、OpenCode、Aider
regions: '[全球] 邮箱注册即可，无需付款信息'
kyc_level: none
start: ''
end: '2027-01-01'
end_time: '00:00'
conditions: 官网首页与定价页的 SIGN UP 下方都写着「New sign-ups are closed right now」，新账号注册通道已关闭，本文按已结束处理；已有账号的免费额度只覆盖 deepseek-v4.1-flash 这一个模型（prompt 与 completion 都计入）；每天 00:00 UTC 重置，不累积；限速 10 RPM、同时 3 个请求；一个邮箱一个账号，注册要过人机验证；要更高额度只能另买加密货币支付的 pass。
steps:
- 到活动页用邮箱注册，过人机验证（一个邮箱一个账号）
- 在控制台生成 API Key（形如 ms-live-…）
- 把 base URL 改成 https://api.megaseek.dev/v1，模型填 deepseek-v4.1-flash，沿用原来的 OpenAI SDK 代码
- 额度每天 00:00 UTC 重置，控制台能看到当日剩余
risk: 现在新用户注册不了，别再按旧教程去试；多账号会被封，别拿它当主力生产 API；限速只有 10 RPM、3 并发，跑批量任务会频繁 429；付费 pass 只提高限速与额度、按加密货币结算；单模型额度用完后没有免费的兜底模型。
source_url: https://megaseek.dev/
source: MegaSeek 官方首页与定价页 2027-01-01 复核：两页的 SIGN UP 按钮下方都写「New sign-ups are closed right now」，新注册已关闭（end 记为 2027-01-01 00:00，即复核时已关闭）；首页仍写「100M tokens a day. Free.」、UTC 00:00 重置、10 RPM / 3 并发，付费 pass 走加密货币｜2026-12-21 核验：页首「100M tokens a day. Free.」、base URL、10 RPM / 3 并发、$0 no card、UTC 00:00 重置）+ 社区 X 帖线索（2026-12-21）
last_verified: '2027-01-01'
verified: true
draft: false
title_en: 'MegaSeek closed new sign-ups: 100M free tokens a day'
value_en: 100M tokens a day, input plus output from one pool, reset at 00:00 UTC
highlight_en: Since 2027-01-01 the homepage and pricing page both say New sign-ups are closed right now, so new accounts cannot be created; existing accounts keep their 100M tokens a day for DeepSeek V4.1 Flash (200K context), and pointing the base URL at api.megaseek.dev/v1 still works with Cline, Cursor, OpenCode or Aider.
regions_en: '[Global] Sign up with an email address; no payment details needed'
conditions_en: The homepage and pricing page both say New sign-ups are closed right now under the sign-up button, so new accounts cannot be created and this entry is treated as ended; for accounts that already exist, the free allowance covers only deepseek-v4.1-flash, with prompts and completions both counted. It resets at 00:00 UTC and does not roll over. Rate limits are 10 requests per minute and 3 concurrent requests. One account per inbox, and sign-up requires passing a human check. More headroom only comes from a crypto-paid pass.
risk_en: New sign-ups are closed, so do not follow older instructions and try to register; multiple accounts get banned, so do not treat this as a production API. At 10 RPM and 3 concurrent requests, batch jobs will hit 429 often. Paid passes only raise limits and are settled in crypto. There is no free fallback model once the daily allowance is spent.
body_en: 'As of 2027-01-01 MegaSeek no longer takes new sign-ups: the homepage and the pricing page both show New sign-ups are closed right now under the sign-up button, so the free offer described here is no longer available to new users and this entry is archived. What existing accounts still have is 100 million free tokens a day for one model 100 million free tokens a day for one model, deepseek-v4.1-flash, which takes a 200K context. Prompts and completions draw from the same daily pool, it resets at 00:00 UTC, and nothing carries over. The endpoint at api.megaseek.dev/v1 speaks the OpenAI API, so swapping the base URL is enough for Cline, Cursor, OpenCode, Aider or the official SDKs. There is no card and no payment step. Limits are 10 requests per minute and 3 concurrent requests, and one account per inbox is enforced, with a human check at sign-up. Anyone needing more buys a crypto-settled pass, which only raises limits.'
steps_en:
- Sign up at the offer page with an email address and pass the human check (one account per inbox)
- Create an API key in the console (looks like ms-live-...)
- Set the base URL to https://api.megaseek.dev/v1, use deepseek-v4.1-flash as the model, and keep your existing OpenAI SDK code
- The allowance resets at 00:00 UTC; the console shows what is left for the day
source_en: 'MegaSeek homepage and pricing page re-read on 2027-01-01: both carry New sign-ups are closed right now under the sign-up button, and the end date is recorded as 2027-01-01 00:00, the point at which the closure was observed; the homepage still says 100M tokens a day. Free. with a 00:00 UTC reset and 10 RPM / 3 concurrent limits, and passes are settled in crypto. Earlier check on 2026-12-21 (headline "100M tokens a day. Free.", base URL, 10 RPM / 3 concurrent, "$0 no card", 00:00 UTC reset) + community X post (2026-12-21)'
---
2027-01-01 复核：MegaSeek 官网首页与定价页的 SIGN UP 按钮下方都写着「New sign-ups are closed right now」，新用户已经注册不了，这条按已结束处理。已有账号仍然有每天 1 亿免费 tokens，只覆盖 deepseek-v4.1-flash 一个模型，200K 上下文；prompt 与 completion 从同一个每日池子里扣，00:00 UTC 重置、不累积。接口 api.megaseek.dev/v1 说的是 OpenAI 协议，把 base URL 换掉就能接 Cline、Cursor、OpenCode、Aider 或官方 SDK，全程不要卡、不要付款方式。限速 10 RPM、同时 3 个请求，一个邮箱只能开一个账号，注册要过人机验证。想要更高额度只能买加密货币结算的 pass，而 pass 只提高限速与额度。
