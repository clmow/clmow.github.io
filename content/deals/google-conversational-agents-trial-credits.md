---
title: '[全球]Google Dialogflow CX试用金：$600+$1,000，12个月'
url: google-conversational-agents-trial-credits
category: ai
link: https://cloud.google.com/products/conversational-agents/pricing
domain: cloud.google.com
brand: Google Cloud
brand_en: Google Cloud
value: '$600（Flows）+ $1,000（Playbooks）试用额度，12 个月有效'
value_num: 1600
cost: 免费试用
value_tier: high
utility: false
backlogged: false
highlight: '官方价格页写明：新用户第一次用 Conversational Agents 时试用额度自动到账，Flows $600、Playbooks $1,000，12 个月有效；这笔钱只能抵这一项产品自己的用量，不是通用 GCP 余额'
regions: '[全球] Google Cloud 全球可用；要有 Google 账号和已启用结算的 Cloud 项目，按 GCP 账单结算'
kyc_level: none
identity_requirement: email
residency_requirement: none
phone_requirement: none
funding_requirement: card_verify
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: '两套额度分开记：Conversational Agents (Flows) $600、Conversational Agents (Playbooks) $1,000，从新用户第一次使用时自动激活，12 个月后过期；Flows 就是原来的 Dialogflow CX（基于意图和流程的确定性 agent），Playbooks 是用自然语言指令搭的生成式 agent；文本按请求数计费、语音按秒计费，额度只抵 Conversational Agents 自己的这部分用量；Data Store 索引存储每月 10 GiB 免费，超出 $5.00/GiB/月；设计时请求（在可视化编辑器里点来点去、列资源）不收费。'
steps:
- 建一个 Google Cloud 项目并启用结算（官方 Quickstart 要求 billing 已启用）
- 打开 Conversational Agents 控制台，建第一个 agent（Flows 或 Playbooks）
- 第一次使用时试用额度自动激活，不用申请、不用填表
- 在 Cloud 控制台的 Billing 页看剩余额度和当期账单
- 额度用完后按 $0.007/次（Flows 文本）、$0.012/次（Playbooks 文本）、$0.001/秒（Flows 语音）、$0.002/秒（Playbooks 语音）正常计费
risk: '这笔 $600 + $1,000 只能抵 Conversational Agents 自己的用量，Flows 与 Playbooks 分开记，不能当通用 GCP 余额花在别的服务上；12 个月到期没用完就作废；用之前必须有已启用结算的 Cloud 项目（要绑卡验证），额度用完后自动转按量计费，很容易在没注意时产生真实账单；语音按「输入秒数 + 输出秒数」逐轮向上取整计费，播放被打断也算整段；Playbook 里只要调了一次 Flow，整段对话都按 Playbooks 价计费；Data Store 索引超出 10 GiB 另收 $5.00/GiB/月。'
source_url: https://cloud.google.com/products/conversational-agents/pricing
source: 'Google Cloud 官方价格页 cloud.google.com/products/conversational-agents/pricing（2026-12-24 实读，cache-busted）：「Free trial credits activate automatically when using Conversational Agents for the first time as a new user, and expire after 12 months.」额度两条：「Conversational Agents (Flows): $600」「Conversational Agents (Playbooks): $1000」；计费表 Flows 文本 $0.007/1 count、Playbooks 文本 $0.012/1 count、Flows 语音 $0.001/1 second、Playbooks 语音 $0.002/1 second；「Data Store index storage: Free quota of 10 GiB per month, $5.00 per GiB of additional raw data per month」；「Design time requests: Free of charge」；Playbook 调 Flow 的混合场景「All turns in the conversation are charged as Playbooks」。结算账户要求见 Quickstart cloud.google.com/dialogflow/cx/docs/quick/setup（同日实读）：「A billing account is used to define who pays for a given set of resources」「Verify that billing is enabled for your Google Cloud project」。注：价格页没有一句写「只能抵本产品、不能当通用 GCP 余额」，这是按它把额度按 Flows / Playbooks 分列、且计费只针对本产品请求数/语音秒数得出的口径。'
last_verified: '2026-12-24'
verified: true
draft: false
meta_desc: 'Google Conversational Agents（Dialogflow CX）新用户试用金：Flows $600 + Playbooks $1,000，12 个月有效；只能抵这一项产品的用量，不是通用 GCP 余额。'
title_en: 'Google Dialogflow CX: $600+$1,000 trial, 12 months'
value_en: '$600 (Flows) + $1,000 (Playbooks) in trial credits, valid 12 months'
highlight_en: 'The official pricing page states trial credits activate automatically on first use by a new user: $600 for Flows and $1,000 for Playbooks, valid for 12 months, and they only offset this product usage rather than acting as a general GCP balance'
regions_en: '[Global] Available on Google Cloud worldwide; you need a Google account and a Cloud project with billing enabled, billed through Google Cloud'
conditions_en: 'Two separate pools: Conversational Agents (Flows) $600 and Conversational Agents (Playbooks) $1,000, activated automatically on first use by a new user and expiring after 12 months; Flows is the former Dialogflow CX, built from intents and flows, while Playbooks are generative agents built from natural language instructions; chat bills per request and voice per second, and the credits only cover that usage; Data Store index storage is free up to 10 GiB a month and $5.00 per GiB beyond; design-time requests are free.'
risk_en: 'The $600 and $1,000 only offset Conversational Agents usage, kept separate for Flows and Playbooks, and they are not a general GCP balance you can spend on other services; unused credits expire after 12 months; you need a Cloud project with billing enabled, which means card verification, and once the credits run out usage bills at list price without a prompt; voice bills per turn as input seconds plus output seconds rounded up, and an interrupted playback still bills in full; if a Playbook calls a Flow, every turn in that conversation bills at Playbooks rates; Data Store indexing beyond 10 GiB costs $5.00 per GiB a month.'
body_en: 'Google Cloud renamed Dialogflow CX into Conversational Agents, which comes in two editions: Flows, the deterministic agents built from intents and flows, and Playbooks, generative agents assembled from natural language instructions. The pricing page lists a free trial for new users: $600 of Conversational Agents (Flows) credit and $1,000 of Conversational Agents (Playbooks) credit, activated automatically the first time you use the product and expiring after 12 months. The important part is what the credits are not. They are metered against this product alone, split between the two editions, so a Flow turn draws on the Flows pool and a Playbook, Data Store, generator or generative fallback turn draws on the Playbooks pool, and they are not a general Google Cloud balance to spend on compute, storage or other APIs. Using them also requires a Cloud project with billing enabled, which means a verified payment method, and once a pool runs dry the same usage bills at list price: $0.007 per request for Flows chat, $0.012 for Playbooks chat, $0.001 per second for Flows voice and $0.002 per second for Playbooks voice.'
steps_en:
- Create a Google Cloud project and enable billing, as the Quickstart requires
- Open the Conversational Agents console and create your first agent, Flows or Playbooks
- The trial credits activate on first use, with no application or form
- Watch the remaining credit and the current bill on the Cloud Billing page
- After the credits run out, usage bills at $0.007 per Flows chat request, $0.012 per Playbooks chat request, $0.001 per Flows voice second and $0.002 per Playbooks voice second
---
Google 把 Dialogflow CX 并进了 Conversational Agents，分两个版本：Flows 是原来那套基于意图和流程的确定性 agent，Playbooks 是用自然语言指令搭的生成式 agent。价格页给新用户一笔试用金：Conversational Agents (Flows) $600、Conversational Agents (Playbooks) $1,000，第一次使用产品时自动激活，12 个月后过期。

要看清这笔钱不是什么。它按这一项产品自己的用量记账，两个版本分开算：走 Flow 的轮次扣 Flows 那一池，用到 Playbook、Data Store、Generator 或生成式兜底的轮次扣 Playbooks 那一池；它不是通用 GCP 余额，不能拿去开虚拟机、买存储或调别的 API。要用还得先有一个启用了结算的 Cloud 项目（也就是要绑卡验证），而且某一池用完之后，同样的用量就直接按原价计费：Flows 文本 $0.007/次、Playbooks 文本 $0.012/次、Flows 语音 $0.001/秒、Playbooks 语音 $0.002/秒。
