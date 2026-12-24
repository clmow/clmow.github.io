---
title: '[全球]SnapDeploy免费档：4个容器，每月100容器小时'
url: snapdeploy-free-tier
category: cloud
link: https://snapdeploy.dev/docs/free-tier
domain: snapdeploy.dev
brand: SnapDeploy
value: 免费档：4 个容器 + 每月 100 容器小时
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 官方免费档页面写明：每账户最多 4 个容器、每月 100 容器小时、免绑卡也没有试用倒计时；代价是约 15 分钟没流量就睡，唤醒要 60–90 秒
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
conditions: '免绑卡、没有试用倒计时；每账户最多 4 个容器，免费规格只有 Small（512MB RAM / 0.25 vCPU），Medium 2GB 与 Large 4GB 要开 Always-On 才给；每月 100 容器小时，睡觉时间不计，按月刷新；每 12 小时最多 5 次部署（一天最多 10 次，失败也算）；约 15 分钟没有流量自动睡，访问时 60–90 秒唤醒；示例应用部署 1 小时后会被停。'
steps:
- 用 GitHub 账号注册 SnapDeploy（官方写免绑卡）
- 连上仓库，选 Small 规格部署
- 在文档的 Free tier 页确认当月容器小时与部署次数还有余量
- 需要常驻再考虑 Always-On，免费档默认会睡
risk: '免费档约 15 分钟无流量就睡，脚本、cron 和 CI 访问唤不醒它，得靠浏览器访问；每 12 小时 5 次部署、失败也算；示例应用 1 小时后停；Medium/Large 规格要付费 Always-On，免费档只有 Small；100 容器小时是每账户共享的，多个容器一起跑会分掉。'
source_url: https://snapdeploy.dev/docs/free-tier
source: 'SnapDeploy 官方文档 Free Tier: Limits and Rules（2026-12-24 11:34 实读，页面自称 Last verified 28 September 2026）：「Every account gets the free tier, with no credit card and no trial clock」；Containers 最多 4 个、每个是独立 AWS Fargate 任务、自带 HTTPS；Size 只有 Small（512 MB RAM / 0.25 vCPU）在免费档，Medium 2GB 与 Large 4GB 需 Always-On；Running time 100 container-hours/月、睡觉不计；Deploys 12 小时内 5 次、一天最多 10 次、失败也算；Sleep 约 15 分钟无流量、唤醒 60–90 秒、脚本与 CI 唤不醒；Sample apps 部署 1 小时后停。'
last_verified: '2026-12-24'
verified: true
draft: false
meta_desc: 'SnapDeploy 免费档：4 个容器、每月 100 容器小时、免绑卡无试用期；约 15 分钟没流量就睡，唤醒 60–90 秒，Medium/Large 要付费。'
title_en: 'SnapDeploy: 4 containers, 100 container-hours a month'
value_en: 'Free tier: 4 containers and 100 container-hours a month'
highlight_en: 'The official free-tier page states up to 4 containers per account, 100 container-hours a month, no credit card and no trial clock; the catch is a container sleeps after about 15 minutes without traffic and takes 60-90 seconds to wake'
regions_en: '[Global] Sign up and go, with no card and no trial period; containers are AWS Fargate tasks, so which regions you can use follows the platform page'
conditions_en: 'No card and no trial clock; up to 4 containers per account, and only the Small size (512MB RAM, 0.25 vCPU) is free while Medium (2GB) and Large (4GB) need Always-On; 100 container-hours a month, shared across containers, refreshed monthly, sleeping time not counted; 5 deploys in any 12 hours (up to 10 a day, failures included); a container sleeps after about 15 minutes without traffic and takes 60-90 seconds to wake; sample apps are stopped an hour after deploy.'
risk_en: 'Free containers sleep after about 15 minutes without traffic and scripts, cron jobs or CI runners cannot wake them, only a browser visit does; deploys are capped at 5 per 12 hours and failures count; sample apps stop after an hour; Medium and Large sizes need paid Always-On, so the free tier is Small only; the 100 container-hours are shared per account, so several containers split them.'
body_en: 'SnapDeploy runs containers as AWS Fargate tasks, and its documentation states the free tier plainly: every account gets it, with no credit card and no trial clock. What you get is up to four containers, each with its own HTTPS address, running 100 container-hours a month in total, on the Small size of 512MB RAM and 0.25 vCPU. Deploys are capped at five in any 12 hours and ten a day, failures included. The trade is availability: a container sleeps after about fifteen minutes without traffic and answers with a 503 until a browser visit wakes it in 60 to 90 seconds, so scripts, cron jobs and CI runners cannot keep it up, and sample apps are stopped an hour after deploy.'
steps_en:
- Sign up to SnapDeploy with a GitHub account (the docs say no card is needed)
- Connect a repository and deploy on the Small size
- Check the Free tier page for the remaining container-hours and deploys this month
- Move to Always-On only if you need it awake, since free containers sleep
---
SnapDeploy 把容器当 AWS Fargate 任务跑，官方文档把免费档写得挺直白：每个账户都有，免绑卡，也没有试用倒计时。给的是最多 4 个容器、每个自带 HTTPS 地址，一个月总共 100 容器小时，规格只有 Small（512MB RAM、0.25 vCPU）。部署限制是 12 小时 5 次、一天最多 10 次，失败也算。代价在可用性：约 15 分钟没流量就睡，访问时用 503 挂着，要靠浏览器访问才在 60–90 秒内唤醒，脚本、cron、CI 都叫不醒；示例应用部署 1 小时后会被停。
