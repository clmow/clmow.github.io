---
title: '[全球]smol machines新号送$10额度：须绑卡，首付前限1台'
url: smol-machines-100-free-credit
category: ai
link: https://smolmachines.com/pricing
domain: smolmachines.com
brand: smol machines
brand_en: smol machines
value: '注册额度$10（绑卡$5+首笔付款后$5）'
value_num: 10
cost: 需要充值
value_tier: low
utility: false
backlogged: false
highlight: '注册额度共 $10：绑卡得 $5、首笔付款后补 $5；必须绑卡才能建 API key / 运行；首付前同时限 1 台（≤2 vCPU / 5GB、月出站 2GB、闲置 3 小时停）'
meta_desc: 'smol machines 注册额度共 $10：绑卡得 $5、首笔付款后补 $5，必须绑卡才能建 API key / 运行；首付前同时限 1 台（≤2 vCPU / 5GB、月出站 2GB、闲置 3 小时停）。'
regions: '[全球] 官方未列开放地区；大陆能否注册官方没写'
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
conditions: '注册额度共$10：绑卡得$5，首笔付款后补$5；必须绑卡才能建API key和运行机器；首笔付款前同时限1台，单机≤2 vCPU / 5GB、月出站2GB、闲置3小时停机；邮箱密码注册验证邮箱前额度不发放、不能建机（此前记录）；同一天同域名或同网络批量注册，后注册的要先付款才发额度（此前记录）；费率据此前实读：base $0.04/机器小时 + $0.05/vCPU小时 + $0.0162/GB小时 + 磁盘$0.0001/GB小时 + 出网$0.05/GB，每台最低计1分钟；须18岁以上。'
steps:
- '用邮箱密码或Google在活动页注册（邮箱注册先点验证邮件，不验证不发额度）'
- '绑卡领取首$5额度（必须绑卡才能建API key/运行）'
- '在console的API Keys建一把key并保存（只显示一次）'
- '照官方示例调api.smolmachines.com/v1/machines建机，首付前只开1台且不超过2 vCPU / 5GB'
- '完成首笔付款补领另外$5，在/console/usage看余额与用量'
risk: '不是纯免费：必须绑卡才能建API key/运行，后$5要完成首笔付款才补；首付前限1台、≤2 vCPU / 5GB、月出站2GB，闲置3小时会停机，别当常驻服务器；邮箱未验证或同网络多号注册会冻结额度（此前记录）；AUP禁挖矿与多号刷额度，违规停号；停机仍收磁盘费，删机才停；免费额度可能更短有效期。'
source_url: https://smolmachines.com/pricing
source: '官方页面2026-12-29核查：注册额度$10（绑卡$5、首笔付款后补$5），必须绑卡才能建API key/运行，首付前同时限1台（≤2 vCPU / 5GB、月出站2GB、闲置3小时停）；费率与邮箱验证、同网络多号等细则据官方页面此前实读（2026-12-14）'
last_verified: '2026-12-29'
verified: true
draft: false
title_en: '[Global] smol machines: $10 signup credit, card required, 1 machine before first payment'
value_en: '$10 signup credit ($5 on adding a card, $5 after first payment)'
highlight_en: 'Signup credit totals $10: $5 when you add a card and another $5 after your first payment; a card is required to create an API key or run anything; before the first payment you are limited to 1 machine at a time (up to 2 vCPU / 5GB, 2GB egress a month, stopped after 3 idle hours)'
regions_en: '[Global] No open-region list is published; mainland China is not addressed'
conditions_en: 'Signup credit totals $10: $5 on adding a card and $5 more after the first payment. A card is required to create an API key and to run machines. Before the first payment, at most 1 machine at a time, up to 2 vCPU / 5GB each, 2GB of egress a month, and machines stop after 3 idle hours. An email-and-password sign-up gets no credit and cannot create machines until the address is verified (earlier record); when many accounts sign up from the same domain or network on one day, later ones receive the credit only after a payment settles (earlier record). Rates from the earlier read: $0.04 per machine-hour plus $0.05 per vCPU-hour, $0.0162 per GB-hour, disk $0.0001 per GB-hour and egress $0.05 per GB, with a one-minute minimum per machine. You must be 18 or over.'
risk_en: 'This is not purely free: a card is required to create an API key or run anything, and the second $5 only lands after a first payment. Before that payment you are limited to 1 machine at up to 2 vCPU / 5GB with 2GB of egress a month, and idle machines stop after 3 hours, so do not treat it as an always-on server. Credit is held until the email is verified, and same-domain or same-network sign-ups on one day get it only after a payment (earlier record). Mining and multi-account credit farming are banned. A stopped machine still pays for disk. Free credit may expire sooner.'
body_en: 'smol machines sells hardware-isolated Linux microVMs: each machine runs its own kernel rather than sharing the host as a container does, and the same engine is open source as smolvm on GitHub under Apache-2.0. The signup credit is $10 in total, split in two: $5 when you add a card and another $5 after your first payment (checked 29 December 2026), and a card is required before you can create an API key or run anything. Before the first payment you can run only 1 machine at a time, up to 2 vCPU / 5GB, with 2GB of egress a month, and a machine idle for 3 hours is stopped. Rates from the earlier read are metered separately: $0.04 per running machine-hour with a one-minute minimum, $0.05 per active vCPU-hour, $0.0162 per GB-hour of memory in use, $0.0001 per GB-hour of disk and $0.05 per GB of egress; on a fully loaded 1 vCPU and 1 GB that is $0.1062 an hour, so the full $10 is roughly 94 machine-hours before disk and egress, and because CPU and memory bill on actual use a lighter workload stretches further. Stopping a machine stops the base, CPU and memory charges while its disk keeps billing, so deleting it is what ends the cost. It is a beta service run by smol machines, inc. in the US with data processed there, under an AUP that requires export-control compliance and bans mining and multi-account credit farming.'
steps_en:
- 'Sign up at the offer page with email and password or Google; an email sign-up gets no credit until the address is verified'
- 'Add a card to claim the first $5; a card is required to create an API key or run anything'
- 'Create an API key under API Keys in the console and save it, since it is shown once'
- 'Create a machine through api.smolmachines.com/v1/machines as in the docs; before the first payment keep to 1 machine at up to 2 vCPU / 5GB'
- 'Make a first payment to claim the other $5, and watch the balance and usage at /console/usage'
source_en: 'Official pages checked 29 December 2026: $10 signup credit ($5 on adding a card, $5 after the first payment), a card required to create an API key or run machines, and before the first payment a limit of 1 machine at a time (up to 2 vCPU / 5GB, 2GB egress a month, stopped after 3 idle hours); rates, email verification and same-network sign-up rules from the earlier official read of 14 December 2026'
meta_desc_en: 'smol machines signup credit totals $10: $5 on adding a card and $5 after the first payment, with a card required to create an API key or run anything; before the first payment, 1 machine at a time (up to 2 vCPU / 5GB, 2GB egress a month, stopped after 3 idle hours).'
---
smol machines 卖的是硬件隔离的 Linux 微虚拟机：每台机器跑自己的内核，不是共享内核的容器，同一套引擎以 smolvm 开源在 GitHub（Apache-2.0）。注册额度共 $10，分两段发：绑卡得 $5、首笔付款后补 $5（2026-12-29核查），且必须绑卡才能建 API key 和运行机器。首笔付款前同时限 1 台，单机 ≤2 vCPU / 5GB、月出站 2GB、闲置 3 小时停机。费率据此前实读分开算：机器运行中每小时 $0.04（最少计 1 分钟）+ 实际用掉的 vCPU 每小时 $0.05 + 实际占用内存每 GB 小时 $0.0162 + 磁盘每 GB 小时 $0.0001 + 出网每 GB $0.05；按 1 vCPU / 1 GB 跑满算是一小时 $0.1062，$10 约合 94 机器小时（不含磁盘和出网），CPU 和内存按实际消耗计，低负载能撑得更久；停机只停基础费、CPU 和内存，磁盘照样计费，删掉机器才停。它是 beta 服务，别当 7×24 常驻服务器用。运营主体是美国的 smol machines, inc.，数据在美区处理，AUP 要求遵守美国出口管制、禁挖矿与多开账号刷额度。
