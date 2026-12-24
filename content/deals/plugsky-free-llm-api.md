---
title: '[全球]Plugsky免费LLM API：新号每5小时约21次/1.04万Token'
url: plugsky-free-llm-api
category: ai
link: https://plugsky.com/pricing
domain: plugsky.com
brand: Plugsky
value: 免费 API（新号每 5 小时约 21 次 / 1.04 万 Token，日参考 100 次 / 5 万）
value_num: 3
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 免绑卡注册即得 2 把 Key，OpenAI 兼容接口可调 plugsky-micro / plugsky-lite；2026-11-02 起的新号实际限额是「滚动 5 小时窗口约 21 次请求 / 10,400 Token」（每天 100 次 / 5 万 Token 只是参考值），老号仍是每 5 小时约 105 次 / 52,000 Token（每天 500 次 / 25 万参考），两档都是 1 并发、30 RPM。
regions: '[全球] 邮箱注册即可，免绑卡；官网未列地区限制'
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
conditions: 注册免费档无需绑卡（官方写 no card），验证邮箱后才能建 Key，一个账号 2 把 Key；限额按滚动 5 小时窗口算：2026-11-02 起的新号约 21 次请求 / 10,400 Token 每窗口（官方把 100 次 / 50,000 Token 标为 daily reference），老号约 105 次 / 52,000 Token 每窗口（每天 500 次 / 250,000 参考）；新号 1 并发、老号 2 并发，两档均 30 RPM，单请求 ≤32K 输入、≤2K 输出；到窗口上限会暂停，窗口滚动后自动恢复；免费账号不会因不活跃被删；免费档只开放 plugsky-micro 与 plugsky-lite。
steps:
- 在 plugsky.com 用邮箱注册（也可 Google 登录），进 Dashboard → API keys
- 创建 Key，把客户端 base_url 设为 https://plugsky.com/v1
- 用 plugsky-micro 或 plugsky-lite 各发一条测试请求
- 在 Dashboard 或 GET /v1/plugsky/usage 看当天用量，注意 30 RPM 与每日上限
risk: '新号看着有「每天 100 次 / 5 万 Token」，实际是按滚动 5 小时窗口切分的（约 21 次 / 10,400 Token），密集调用会很快撞窗口、暂停到窗口滚动；老号的 500 次 / 25 万 Token 同样是日参考，实际按 5 小时约 105 次 / 52,000 Token；免费档只有 micro/lite 两款、2 把 Key、单请求 32K 输入 / 2K 输出，长文会被截断；站点较新，额度与条款随时可能改。'
source_url: https://plugsky.com/faq
source: Plugsky 官方定价页（2026-11-23 读取：Free $0 免绑卡、新号 100 次 / 5 万 Token / 1 并发、老号 500 次 / 25 万 / 2 并发、30 RPM、32K 输入 / 2K 输出）+ 官方 FAQ 与隐私政策（不训练、免费档兜底渠道仅留反滥用日志）+ 官方文档（base_url）+ 实测 GET /v1/models 返回 39 款、micro 与 lite 为 free 档（2026-11-23）｜2026-12-24 复读 plugsky.com/pricing 与 plugsky.com/free-api-key（cache-busted）：新号「about 21 requests and 10,400 tokens per rolling 5-hour window (100 / 50,000 per day reference)」，老号「about 105 requests and 52,000 tokens per rolling 5-hour window (500 / 250,000 per day reference)」，1 并发、30 RPM、32K/2K 单请求上限、2 把 Key；「Free accounts are not deleted for inactivity; at the window limit the account pauses and resumes automatically.」
last_verified: '2026-12-24'
verified: true
draft: false
title_en: 'Plugsky free API: 21 requests per 5-hour window'
value_en: 'Free API: about 21 requests and 10,400 tokens per rolling 5-hour window'
highlight_en: 'Sign up with no card and get two API keys for an OpenAI-compatible endpoint serving plugsky-micro and plugsky-lite; accounts created from 2 November 2026 actually get about 21 requests and 10,400 tokens per rolling 5-hour window, with 100 requests and 50,000 tokens a day only as the reference, while older accounts keep about 105 requests and 52,000 tokens per window, both at one concurrent request and 30 RPM'
regions_en: '[Global] Sign up with an email, no card needed; the site lists no country restriction'
conditions_en: 'The free tier needs no card; verify the email to unlock key creation and you get two keys per account; limits run on a rolling 5-hour window, so accounts created from 2 November 2026 get about 21 requests and 10,400 tokens per window with 100 requests and 50,000 tokens as the daily reference, while older accounts get about 105 requests and 52,000 tokens per window against 500 and 250,000; one concurrent request for new accounts and two for older ones, 30 RPM either way, and 32K input and 2K output per request; at the limit the account pauses and resumes as the window rolls, and free accounts are not deleted for inactivity; only plugsky-micro and plugsky-lite are included.'
risk_en: 'The daily 100 requests and 50,000 tokens are split across a rolling 5-hour window, so a burst meets about 21 requests and 10,400 tokens before the account pauses until the window rolls, and older accounts face the same logic at about 105 requests and 52,000 tokens; the free tier carries only micro and lite models, two keys and a 32K input and 2K output ceiling per request; the site is young, so allowances and terms can change.'
body_en: 'The Free plan costs $0, needs no card and includes two API keys for plugsky-micro and plugsky-lite, 30B total parameters with about 3B active and a per-request ceiling of 32K input and 2K output. The endpoint is fully OpenAI-compatible at https://plugsky.com/v1 (api.plugsky.com/v1 also answers) with streaming, tool calling and JSON mode. Allowances differ by account age: accounts created from 2 November 2026 get 100 requests and 50,000 tokens a day with one concurrent request, while earlier accounts keep 500 requests and 250,000 tokens with two until the provider finishes migrating them. Both are limited to 30 RPM, reset at 00:00 UTC and return 429 when exhausted. The privacy policy states prompts and completions are not used to train models.'
steps_en:
- Sign up at plugsky.com with an email (Google sign-in also works) and open Dashboard then API keys
- Create a key and set your client's base_url to https://plugsky.com/v1
- Send one test request each to plugsky-micro and plugsky-lite
- Watch daily usage in the Dashboard or GET /v1/plugsky/usage, keeping 30 RPM and the daily cap in mind
source_en: 'Plugsky official pricing page (read 2026-11-23: Free $0, no card, new accounts 100 requests / 50,000 tokens / 1 concurrent, older 500 / 250,000 / 2, 30 RPM, 32K input / 2K output) + official FAQ and privacy policy (no training, anti-abuse logs on free-tier failover) + official docs (base_url) + live GET /v1/models returning 39 models with micro and lite on the free tier (2026-11-23)'
---
免费档 $0、不绑卡，含两把 API Key，可调 plugsky-micro 与 plugsky-lite（30B 总参数 / 约 3B 激活，单请求上限 32K 输入 / 2K 输出）。接口 100% 兼容 OpenAI，base_url 填 https://plugsky.com/v1（api.plugsky.com/v1 同样可用），流式、工具调用、JSON 模式都支持。额度分新旧两档：2026-11-02 起注册的新号为每天 100 次请求 / 5 万 Token、1 并发；此前的老号保留 500 次 / 25 万 Token、2 并发，官方称老号迁移完成后会统一。两档一律 30 RPM，每天 00:00 UTC 重置，超量返 429。隐私政策写明不用提示词与生成结果训练模型。
