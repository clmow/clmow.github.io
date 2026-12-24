---
title: '[全球]Kilo Code免费模型：Nemotron 3.5 Super VL与3 Ultra'
url: kilo-code-free-models
category: ai
link: https://kilo.ai/landing/free-models
domain: kilo.ai
brand: Kilo Code
value: '免费模型 2 款（Nemotron 3.5 Super VL / Nemotron 3 Ultra，最大 1M 上下文）'
value_num: 0
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: '官方免费模型页当前列出 2 款 $0 输入 / $0 输出的模型：Nemotron 3.5 Super VL（多模态 MoE）与 Nemotron 3 Ultra，最大上下文 1M；这份名单是活的——由 Kilo 的实时模型价格生成，上游一改价或下架就会变'
regions: '[全球] kilo.ai，Kilo 账号（VS Code / JetBrains 插件、CLI 或云端 Reviewer 都用同一账号）'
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
conditions: '免费模型是「当前被 Kilo 托管且输入输出价格都是 $0」的那些，页面自己写明这份清单随上游价格变动自动更新，官方也写了 hosted promotions can end；除了单独挑模型，还有 Auto Free（模型 ID kilo-auto/free），把请求自动路由到当时可用的免费模型；免费模型同时用于编码会话和后台任务（会话标题、上下文摘要），默认这些后台任务也会扣额度，要省钱得自己切到 free 模型；页面当前列出 2 款免费模型、目录共 164 款。'
steps:
- 装 Kilo Code 插件（VS Code / JetBrains）或 CLI，登录 Kilo 账号
- 在模型选择器里输入 free 过滤，挑标着 (free) 的模型；或直接用 Auto Free（kilo-auto/free）
- 后台任务（标题、摘要）也切到 free 模型，否则会照常扣额度
- 定期回 kilo.ai/landing/free-models 看名单，上游改价就会变
risk: '这份免费名单是动态的：官方写明 hosted promotions can end，页面按实时价格生成，随时可能只剩一款或清零，别把它当长期稳定额度；Auto Free 可能把请求路由到会记录 prompt 并用于改进服务的 provider，官方明确提示「Do not submit personal or confidential data when using Auto Free」，尤其会走到 NVIDIA 的免费端点（trial use only、会被记录用于改进产品），隐私与公司代码别用这条路；后台任务默认也消耗额度，不切 free 模型照样产生费用；模型可用性随上游定价变动，今天能用的明天可能标价。'
source_url: https://kilo.ai/landing/free-models
source: 'Kilo Code 官方免费模型页 kilo.ai/landing/free-models（2026-12-24 实读，cache-busted）：「Free models 2」「Largest context 1M」「Catalog 164」「Only active hosted models with $0 input and $0 output pricing … appear in this ranked section」「Free AI coding models in Kilo are active hosted models with zero input-token and zero output-token pricing … hosted promotions can end … When a provider changes pricing or Kilo adds another free model, this list updates from the same model data used by the app.」；免费两款为「Nemotron 3.5 Super VL (free)」与「Nemotron 3 Ultra (free)」，前者为 NVIDIA 开放多模态 MoE（12B 激活 / 120B 总参数）；文档 kilo.ai/docs/getting-started/using-kilo-for-free 同日实读：「Auto Free may route your requests to providers that log prompts and outputs and use them to improve their services. Do not submit personal or confidential data when using Auto Free. In particular, it may route to NVIDIA''s free endpoints.」「For NVIDIA free endpoints (Super/Ultra/etc): Trial use only … Your use is logged for security purposes and to improve NVIDIA products and services.」；定价页 kilo.ai/pricing 同日实读含 Auto Free 与各档价格。'
last_verified: '2026-12-24'
verified: true
draft: false
meta_desc: 'Kilo Code 当前免费模型：Nemotron 3.5 Super VL 与 Nemotron 3 Ultra，$0 输入输出、最大 1M 上下文；名单随上游定价动态变化，Auto Free 会走 NVIDIA 免费端点并记录数据。'
title_en: 'Kilo Code free models: Nemotron 3.5 Super VL and 3 Ultra'
value_en: 'Two free models, Nemotron 3.5 Super VL and Nemotron 3 Ultra, up to 1M context'
highlight_en: 'The official free-models page currently lists two models at $0 input and $0 output, Nemotron 3.5 Super VL and Nemotron 3 Ultra, with a 1M maximum context; the list is live, generated from Kilo model pricing, so an upstream price change or removal alters it'
regions_en: '[Global] kilo.ai, with one Kilo account across the VS Code and JetBrains extensions, the CLI and the cloud Reviewer'
conditions_en: 'Free models are the ones Kilo currently hosts at zero input and zero output pricing, and the page states the list updates from live model data while hosted promotions can end; besides picking a model, Auto Free (kilo-auto/free) routes requests to whichever free models are available; free models also serve background tasks such as session titles and context summaries, which otherwise consume credits; the page currently lists two free models out of a 164-model catalog.'
risk_en: 'The free list is dynamic: the page is generated from live pricing and the docs say hosted promotions can end, so it can shrink to one model or none without notice; Auto Free may route requests to providers that log prompts and use them to improve their services, and the docs say not to submit personal or confidential data there, especially since it may route to NVIDIA free endpoints that log usage for trial evaluation; background tasks consume credits by default unless you switch them to a free model; availability follows upstream pricing, so what is free today may be priced tomorrow.'
body_en: 'Kilo Code is a coding agent that runs in VS Code, JetBrains, a CLI and the cloud, and it keeps a small set of hosted models at zero input and zero output pricing. The official free-models page currently lists two of them, Nemotron 3.5 Super VL and Nemotron 3 Ultra, with a maximum context of 1M, alongside a 164-model catalog and a note that the list is generated from live model data. That last part is the catch: hosted promotions can end, so a free model can be repriced or removed and the page follows within the same data the app uses. The easier entry point is Auto Free, the kilo-auto/free tier that routes each request to whichever free model is available, but the docs attach a warning to it, since it may route to providers that log prompts and use them to improve their services, NVIDIA free endpoints among them, and they say plainly not to submit personal or confidential data on that path. Background work such as session titles and context summaries also spends credits unless you point it at a free model.'
steps_en:
- Install the Kilo Code extension for VS Code or JetBrains, or the CLI, and sign in to a Kilo account
- Type free in the model picker and choose a model labelled (free), or use Auto Free through kilo-auto/free
- Point background tasks such as titles and summaries at a free model too, since they spend credits otherwise
- Check kilo.ai/landing/free-models periodically, because an upstream price change updates the list
---
Kilo Code 是个跑在 VS Code、JetBrains、CLI 和云端的编码 agent，它把少数托管模型保持在输入输出都 $0 的价格上。官方免费模型页现在列的是两款：Nemotron 3.5 Super VL 和 Nemotron 3 Ultra，最大上下文 1M，同时页面上写着目录共 164 款、免费名单由实时模型数据生成。

关键就在这句「由实时数据生成」：官方也写了 hosted promotions can end，上游一改价或下架，名单跟着变，今天免费的模型明天可能就标价了。想省事可以直接用 Auto Free（kilo-auto/free），它会自动把请求路由到当时可用的免费模型——但官方对这条路有明确警告：可能路由到会记录 prompt 并用于改进服务的 provider，包括 NVIDIA 的免费端点，并写着「Do not submit personal or confidential data when using Auto Free」。另外会话标题、上下文摘要这类后台任务默认也扣额度，不切到免费模型照样产生费用。
