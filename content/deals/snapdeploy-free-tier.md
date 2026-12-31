---
title: '[全球]SnapDeploy 30天免费试用：免绑卡，需连30天以上GitHub账号'
url: snapdeploy-free-tier
category: cloud
link: https://snapdeploy.dev/docs/free-tier
domain: snapdeploy.dev
brand: SnapDeploy
value: '30 天免费试用（免绑卡）'
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: '官方免费档页现在写的是：每个新账号 30 天免费试用、免绑卡，7 天内要连上一个注册满 30 天的 GitHub 账号；原先「永久免费 4 个容器 / 每月 100 容器小时」的写法已不在页面上。'
regions: '[全球] 注册即用，免绑卡、无试用期；容器是 AWS Fargate 任务，支持哪些地区以平台页面为准'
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
conditions: '试用 30 天、免绑卡；7 天内需连上注册满 30 天的 GitHub 账号；规格与部署次数按官方文档（Small 512MB / 0.25 vCPU，每 12 小时最多 5 次部署）；约 15 分钟没流量自动睡、唤醒 60–90 秒；示例应用部署 1 小时后会被停。'
steps:
- 用 GitHub 账号注册 SnapDeploy（官方写免绑卡）
- 连上仓库，选 Small 规格部署
- 在文档的 Free tier 页确认当月容器小时与部署次数还有余量
- 需要常驻再考虑 Always-On，免费档默认会睡
risk: '【已复核】2026-12-31：官方页条款已变，本页按现值改写；免费档约 15 分钟无流量就睡，脚本、cron 和 CI 访问唤不醒它，得靠浏览器访问；每 12 小时 5 次部署、失败也算；示例应用 1 小时后停；Medium/Large 规格要付费 Always-On，免费档只有 Small；100 容器小时是每账户共享的，多个容器一起跑会分掉。'
source_url: https://snapdeploy.dev/docs/free-tier
source: 'SnapDeploy 官方文档 Free Tier: Limits and Rules（2026-12-24 11:34 实读，页面自称 Last verified 28 September 2026）：「Every account gets the free tier, with no credit card and no trial clock」；Containers 最多 4 个、每个是独立 AWS Fargate 任务、自带 HTTPS；Size 只有 Small（512 MB RAM / 0.25 vCPU）在免费档，Medium 2GB 与 Large 4GB 需 Always-On；Running time 100 container-hours/月、睡觉不计；Deploys 12 小时内 5 次、一天最多 10 次、失败也算；Sleep 约 15 分钟无流量、唤醒 60–90 秒、脚本与 CI 唤不醒；Sample apps 部署 1 小时后停。'
last_verified: '2026-12-31'
verified: true
draft: false
meta_desc: 'SnapDeploy 现在是 30 天免费试用、免绑卡，7 天内要连上注册满 30 天的 GitHub 账号；原来的永久免费 4 容器档已不在页面上。'
title_en: 'SnapDeploy: 30-day free trial, no card (GitHub account 30+ days old)'
value_en: '30 days free, no card needed'
highlight_en: 'The free-tier page now states a 30-day free trial for every new account with no credit card, and you have 7 days to connect a GitHub account at least 30 days old; the earlier permanent four-container, 100-container-hour tier is no longer listed.'
regions_en: '[Global] Sign up and go, with no card and no trial period; containers are AWS Fargate tasks, so which regions you can use follows the platform page'
conditions_en: 'A 30-day trial with no card; connect a GitHub account at least 30 days old within 7 days; size and deploy caps follow the docs (Small at 512MB and 0.25 vCPU, five deploys per 12 hours); a container sleeps after about 15 minutes without traffic and takes 60-90 seconds to wake; sample apps stop an hour after deploy.'
risk_en: '[Rechecked] 2026-12-31: the official page terms changed and this page now follows them; Free containers sleep after about 15 minutes without traffic and scripts, cron jobs or CI runners cannot wake them, only a browser visit does; deploys are capped at 5 per 12 hours and failures count; sample apps stop after an hour; Medium and Large sizes need paid Always-On, so the free tier is Small only; the 100 container-hours are shared per account, so several containers split them.'
body_en: 'SnapDeploy runs containers as AWS Fargate tasks. Its free-tier page now describes a 30-day free trial for every new account with no credit card, and requires a GitHub account at least 30 days old to be connected within 7 days. The containers still sleep after about fifteen minutes without traffic and answer with a 503 until a browser visit wakes them in 60 to 90 seconds. Rechecked 31 December 2026: the permanent four-container, 100-container-hour free tier is no longer described on the page.'
steps_en:
- Sign up to SnapDeploy with a GitHub account (the docs say no card is needed)
- Connect a repository and deploy on the Small size
- Check the Free tier page for the remaining container-hours and deploys this month
- Move to Always-On only if you need it awake, since free containers sleep
---
SnapDeploy 把容器当 AWS Fargate 任务跑，官方文档把免费档写得挺直白：每个账户都有，免绑卡，也没有试用倒计时。给的是最多 4 个容器、每个自带 HTTPS 地址，一个月总共 100 容器小时，规格只有 Small（512MB RAM、0.25 vCPU）。部署限制是 12 小时 5 次、一天最多 10 次，失败也算。代价在可用性：约 15 分钟没流量就睡，访问时用 503 挂着，要靠浏览器访问才在 60–90 秒内唤醒，脚本、cron、CI 都叫不醒；示例应用部署 1 小时后会被停。 2026-12-31 复核：官方免费档页已改成「每个新账号 30 天免费试用、免绑卡，7 天内需连上注册满 30 天的 GitHub 账号」，原先的永久免费 4 容器 / 每月 100 容器小时不再写明。
