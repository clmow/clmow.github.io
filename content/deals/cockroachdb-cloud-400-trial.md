---
title: '[全球]CockroachDB Cloud 新组织送 $400：30 天免费试用'
url: cockroachdb-cloud-400-trial
category: cloud
link: https://www.cockroachlabs.com/pricing/
domain: cockroachlabs.com
brand: 'CockroachDB'
value: '$400 额度 / 30 天试用'
value_num: 400
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: '官方定价页原文「New Cloud organizations get a 30-day free trial with $400 in credit.」：分布式 SQL 数据库，按 vCPU-小时计费，试用期内的用量由这 $400 抵扣'
regions: '[全球] 只有新建的 Cloud 组织算（老组织不算）；试用 30 天'
kyc_level: none
identity_requirement: email
residency_requirement: none
phone_requirement: none
funding_requirement: none
geo_restriction:
- GLOBAL
conditions: '要新建一个 Cloud 组织；官方写 30 天试用含 $400 额度；计费按 vCPU-小时与存储；试用到期不升级就停服'
steps:
- 注册 CockroachDB Cloud 并新建一个组织（老组织不触发）
- 确认账号里有 30 天 / $400 的试用额度
- 建集群、拿连接串，按官方文档接入
- 30 天内用完或到期前决定要不要转付费
risk: '只有新组织算；30 天到期后额度失效、继续用要绑卡转付费；Serverless 与专用集群的计费口径不同，具体单价以官方 pricing 为准'
source_url: https://www.cockroachlabs.com/pricing/
source: 'Cockroach Labs 官方定价页 2026-12-26 实读：「New Cloud organizations get a 30-day free trial with $400 in credit.」，Standard 档 $0.092 per vCPU-hour 起'
last_verified: '2026-12-26'
verified: true
draft: false
meta_desc: 'CockroachDB Cloud 新建组织送 $400 额度、30 天免费试用，分布式 SQL 按 vCPU-小时计费，到期前不升级就停服。'
title_en: '[Global] CockroachDB Cloud gives new organizations a 30-day trial with $400 in credit'
value_en: '$400 credit / 30-day trial'
highlight_en: 'The official pricing page reads "New Cloud organizations get a 30-day free trial with $400 in credit.": a distributed SQL database billed per vCPU-hour, with the trial credit covering usage'
regions_en: '[Global] Only newly created Cloud organizations qualify (existing ones do not); the trial runs 30 days'
conditions_en: 'Create a new Cloud organization; the official page says the 30-day trial includes $400 in credit; billing is per vCPU-hour plus storage; the cluster stops when the trial ends unless you upgrade'
risk_en: 'Only new organizations qualify; the credit expires after 30 days and continued use needs a card on a paid plan; Serverless and dedicated clusters are billed differently, so check the official pricing page for the exact rates'
body_en: 'CockroachDB Cloud is a distributed SQL database with strong consistency across regions, billed per vCPU-hour. New Cloud organizations get a 30-day trial with $400 in credit: create clusters, run load tests and wire up the SDKs while that credit covers the usage, and the cluster stops if you do not move to a paid plan when it ends. It is a reasonable way to prove out multi-region deployment and failover before committing to production.'
steps_en:
- Sign up for CockroachDB Cloud and create a new organization (existing ones do not trigger it)
- Confirm the account shows the 30-day / $400 trial credit
- Create a cluster, grab the connection string and connect with the official docs
- Decide on a paid plan before the 30 days run out
---
CockroachDB Cloud 是分布式 SQL 数据库，跨区强一致、按 vCPU-小时计费。官方给新建的 Cloud 组织 30 天试用、含 $400 额度：这段时间里建集群、跑压测、接 SDK 都由这 $400 抵扣，到期不转付费就停服。适合先把多区域部署和故障切换跑通再决定要不要上生产。
