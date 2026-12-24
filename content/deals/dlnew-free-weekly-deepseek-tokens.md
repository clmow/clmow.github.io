---
title: '[全球]dl.new免费档：每周1000万DeepSeek tokens，免绑卡'
url: dlnew-free-weekly-deepseek-tokens
category: ai
link: https://dl.new/pricing
domain: dl.new
brand: dl.new
value: '免费档：每周约 1,000 万 DeepSeek V4.1 Flash tokens（按 95.5% 缓存命中折算）'
value_num: 0
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: '官方价格页与条款都写明：Free 档 $0、免绑卡、GitHub 登录，每周约 1,000 万 DeepSeek V4.1 Flash tokens；这 1,000 万是按 95.5% 缓存命中折算的「真实 token」，按官方计量公式折算，不命中缓存时每周实际只有约 64 万计数 token'
regions: '[全球] dl.new（运营方 Directionally Local Inc.，美国特拉华）；GitHub 登录，免绑卡'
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
conditions: 'Free 档每周约 1,000 万 DeepSeek V4.1 Flash tokens（官方口径约 10M、95.5% 缓存命中已折算），免绑卡，用 GitHub 登录；官方计量规则：缓存命中的输入 token 算 0.02 个计数 token、其余输入与输出 token 各算 1 个，所以 1,000 万真实 token 对应的计数额度约 64.1 万（10,000,000 × (0.955×0.02 + 0.045×1)），缓存命中越少，能用的真实 token 越接近这个计数上限；计量按「计数 token」：缓存命中的输入 token 只算 2%，其余输入与输出 token 各算 1，所以缓存命中率低于 95.5% 时拿到的真实 token 会少于 1,000 万；每周一 00:00 UTC 重置，用不完不累计；免费档只覆盖 DeepSeek V4.1 Flash，到量后请求暂停到下周一，不扣费也不自动加量；一人一个免费账号（人 + GitHub 账号 + 邮箱三者各一份），新注册或被标记的 GitHub 账号可能被拒或被限；最低年龄 16 岁；官方保留随时改或停掉免费档的权利。平台是第三方路由，同一命令行可切 Claude Code / OpenCode / Codex / Pi / T3 Code，也能用 dl api-key 生成 key 给任何 OpenAI SDK 用。推理不是 DeepSeek 官方 API：官方隐私政策写明 DeepSeek V4.1 Flash 由 Inferact、Relace、DeepInfra 或 Open Relay 四家之一承接（按当时表现择一），四家都不拿请求训练模型；Relace 与 DeepInfra 不留存内容（Relace 只在内存里短暂持有、DeepInfra 不落盘），Open Relay 不保留不记录，Inferact 只在处理与交付服务所需时间内保留；dl.new 自己不存 prompt、代码与文件内容，只留 90 天的会话摘要 + 安全标签（免费会话第 1、10、30 次请求时生成，60 字以内）用于风控。'
steps:
- 用 GitHub 账号登录 dl.new（免费档不需要绑卡）
- 装命令行：curl -fsSL https://dl.new | sh，然后在项目目录里跑 dl claude / dl opencode / dl codex
- 要给别的工具用就 dl api-key <name> 生成 key（或在 dl.new/keys 里建），贴进对应客户端
- 在 dl.new/usage 看本周已用的「计数 token」和折算后的真实 token
- 到量就等每周一 00:00 UTC 重置，或换付费档
risk: '那 1,000 万是折算值不是硬额度：计量按缓存命中算 0.02、其余算 1，按官方公式折算，完全不命中缓存时一周实际只有约 64 万计数 token——照标题按 1,000 万理解会落差很大；每周一 00:00 UTC 重置，用不完清零；一人一个免费账号（人、GitHub、邮箱各一份），新号或被标记的 GitHub 账号可能被拒或被限，拿多号刷会被封；免费只含 DeepSeek V4.1 Flash，到量后请求直接暂停；官方写明可随时改或停掉免费档；这是第三方路由平台（模型由 DeepSeek 提供，另有 Autoloops、DeepInfra、Fireworks 等 provider 兜底），不是 DeepSeek 官方服务。'
source_url: https://dl.new/pricing
source: 'dl.new 官方价格页 dl.new/pricing（2026-12-24 实读，cache-busted）：「Free — $0 no card — 10M tokens/week of DeepSeek V4.1 Flash 1214 (95.5% caching applied). Sign in with GitHub.」；官方条款 dl.new/terms 同日实读：「Free, $0: about 10M DeepSeek V4.1 Flash tokens a week (95.5% caching applied). No card. Sign in with GitHub.」「The token numbers we show are real tokens with 95.5% caching applied … We enforce the limits in counted tokens: a cached input token counts as 2% of a token, and every other input or output token counts as one. If less of your input is cached, you get fewer real tokens than the number shown.」「Weekly limits reset every Monday at 00:00 UTC. Unused tokens don''t carry over.」「One Free account per person, GitHub account and email. We may decline or limit a Free account, for example a new or flagged GitHub account.」「Free covers DeepSeek V4.1 Flash only.」「We may change or stop the Free plan at any time.」「You must be at least 16.」；运营方「Directionally Local Inc., a Delaware corporation」。模型出处：DeepSeek 官方公告 www.deepseek.com/news/deepseek-v4-1-flash（2026-09-09，同日实读）确认 V4.1 Flash 为 DeepSeek 自家模型；该公告页与 deepseek.com 首页均未写公司所在地，故本条不写「杭州」这类未经原文确认的地点。'
last_verified: '2026-12-24'
verified: true
draft: false
meta_desc: 'dl.new 免费档：GitHub 登录、免绑卡，每周约 1,000 万 DeepSeek V4.1 Flash tokens（按 95.5% 缓存命中折算，命中率低则更少）；一人一号，只含这一款模型。'
title_en: 'dl.new: 10M free DeepSeek tokens a week, no card'
value_en: 'Free tier: about 10M DeepSeek V4.1 Flash tokens a week, with 95.5% caching applied'
highlight_en: 'The pricing page and the terms both state the Free plan is $0 with no card, GitHub sign-in, and about 10M DeepSeek V4.1 Flash tokens a week; that figure is real tokens with 95.5% caching applied, and by the official formula the same allowance is only about 641,000 counted tokens when nothing is cached'
regions_en: '[Global] dl.new, operated by Directionally Local Inc. of Delaware; GitHub sign-in and no card'
conditions_en: 'The Free plan gives about 10M DeepSeek V4.1 Flash tokens a week with 95.5% caching applied, needs no card and uses GitHub sign-in; limits are enforced in counted tokens, where a cached input token counts as 0.02 of a token and every other input or output token counts as one, so the same weekly allowance is about 641,000 counted tokens when nothing is cached; the weekly limit resets every Monday at 00:00 UTC with no carryover; Free covers DeepSeek V4.1 Flash only and pauses at the limit without charging overage; one Free account per person, GitHub account and email, and new or flagged GitHub accounts may be declined or limited; you must be at least 16; the terms allow the operator to change or stop the Free plan at any time.'
risk_en: 'The 10M figure is a converted number rather than a hard quota: with a cached input token counting as 0.02 and everything else as one, the official formula leaves about 641,000 counted tokens a week when nothing is cached, a large gap from the headline; limits reset every Monday at 00:00 UTC and unused tokens do not carry over; it is one Free account per person, GitHub account and email, new or flagged GitHub accounts may be declined or limited, and multiple accounts get closed; Free covers only DeepSeek V4.1 Flash and requests pause at the limit; the terms let the operator change or stop the Free plan at any time; this is a third-party router (the model comes from DeepSeek, with providers such as Autoloops, DeepInfra and Fireworks behind it), not a DeepSeek service.'
body_en: 'dl.new is a router for coding agents: one command, no provider keys, and Claude Code, OpenCode, Codex and others run on DeepSeek, Kimi, GLM or Hy4. Its Free plan costs nothing, needs no card and takes a GitHub sign-in, and it gives about 10 million DeepSeek V4.1 Flash tokens a week. The number deserves a second look. The operator shows real tokens with 95.5% caching applied, and it enforces limits in counted tokens where a cached input token counts as 2% of a token and every other input or output token counts as one, so a lower cache hit rate delivers fewer real tokens than the headline. The rest of the rules are ordinary: the allowance resets every Monday at 00:00 UTC with no carryover, Free covers only DeepSeek V4.1 Flash, requests pause at the limit with no overage charge, it is one account per person, GitHub account and email, the minimum age is 16, and the terms allow the Free plan to change or end at any time. The model is DeepSeek''s own V4.1 Flash, while the platform is a Delaware company, so this is a third-party router rather than a DeepSeek service: the privacy policy says the model is served by Inferact, Relace, DeepInfra or Open Relay, none of which trains on the requests, and Relace and DeepInfra keep no content, while dl.new itself stores no prompts, code or files and keeps only a 90-day session summary with a safety label for abuse control.'
steps_en:
- Sign in to dl.new with a GitHub account, with no card needed on the Free plan
- Install the CLI with curl -fsSL https://dl.new | sh, then run dl claude, dl opencode or dl codex inside a project
- For other tools, create a key with dl api-key <name> or at dl.new/keys and paste it into the client
- Watch counted and real usage for the week at dl.new/usage
- At the limit, wait for the Monday 00:00 UTC reset or move to a paid plan
---
dl.new 是给编码 agent 用的路由器：一条命令、不用自己配 provider key，就能让 Claude Code、OpenCode、Codex 这些客户端跑在 DeepSeek、Kimi、GLM、Hy4 上。它的 Free 档不要钱、免绑卡、用 GitHub 登录，每周给约 1,000 万 DeepSeek V4.1 Flash tokens。

这个数字得看仔细。官方口径是「按 95.5% 缓存命中折算后的真实 token」，而限额是按「计数 token」扣的：缓存命中的输入 token 只算 2%，其余输入和输出 token 各算 1。也就是说缓存命中率低于 95.5% 时，实际能用的真实 token 会少于 1,000 万。

其余规则比较常规：每周一 00:00 UTC 重置，用不完不累计；免费只覆盖 DeepSeek V4.1 Flash，到量后请求暂停、不扣超量费；一人一个免费账号（人、GitHub 账号、邮箱各一份），新注册或被标记的 GitHub 账号可能被拒或被限，最低 16 岁；官方保留随时改或停掉免费档的权利。模型是 DeepSeek 自家的 V4.1 Flash，平台方是特拉华公司 Directionally Local Inc.——所以这是第三方路由，不是 DeepSeek 官方服务：官方隐私政策写明这一款由 Inferact、Relace、DeepInfra 或 Open Relay 四家之一承接，四家都不拿请求训练模型，其中 Relace 和 DeepInfra 不留存内容；dl.new 自己也不存 prompt、代码和文件，只留一份 90 天的会话摘要加安全标签做风控。
