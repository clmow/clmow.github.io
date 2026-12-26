---
title: '[全球]The Vibe Hosting 免费容器：免注册免绑卡，每月$0.90额度'
url: thevibehosting-free-tier
category: cloud
link: https://thevibehosting.com/pricing
domain: thevibehosting.com
brand: The Vibe Hosting
value: $0.90/月免费额度（256MB 容器）
value_num: 0
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: 免注册、免手机、免绑卡：一次 curl 就拿到 root Ubuntu 容器 + 自动 HTTPS 子域名；每月 $0.90 额度，256MB 内存、每网络 2 台，闲置约 10 分钟休眠，醒来文件都在
regions: '[全球] 容器跑在 gVisor 沙箱，捷克个人开发者运营，无 SLA'
kyc_level: none
start: ''
end: ''
conditions: 匿名档每月 $0.90 额度、单机最多 256MB 内存、每网络 2 台、闲置约 10 分钟休眠（RAM 不计费，磁盘照扣）；CPU 最多 2 核且免费；磁盘 $0.25/GB/月（上限 20GB/台）、出站 $0.10/GB、RAM $0.005/GB-小时（仅清醒时计费）；免费额度每月重置不累计，用完机器暂停；一人一号，多开或给多个账号验证会被连坐封号；出站 SMTP 被封，条款禁止代理/VPN/隧道/探针/爬虫/SEO 垃圾站。
steps:
- 让 agent 直接跑 curl -sX POST https://thevibehosting.com/create（或让 agent 读 thevibehosting.com/SKILL.md 部署），返回 root SSH、https://xxx.thevibehosting.com 子域名和 api_key
- 静态文件放 /root/www；跑应用就在 /root/run.sh 里启动并监听 80 端口，进程崩了会自动重启
- 要常开就验证账号：手机收 SMS，或用邮箱 + 一次性 $1（这 $1 全额进额度），额度升到 $2.25/月、内存上限 2GB、可绑 3 个自有域名
- 用 GET /account/billing 查余额和当前烧钱速度；每月 1 号免费额度重置，买的额度不会过期
risk: 捷克个人开发者（@LadaHrbacek）单打独斗，条款写明不提供 SLA 和可用性承诺，备份「尽力而为」且不保证可恢复，重要数据必须自己另存。跑的是 gVisor 沙箱容器不是独立 VPS，条款允许运营方随时扫描并查看容器内容。硬雷区：严禁把机器当代理/VPN/隧道/出口节点，禁 Tor/I2P、跳板机、哪吒/komari 这类探针面板、BT/aaPanel/1Panel/x-ui/3x-ui 控制面板、批量爬虫、把第三方 AI/SaaS 账号转成共享 API 的 2api 反代、SEO 垃圾站与门页；违规直接封号不说明理由，来源网络地址 180 天内不能再开匿名机。匿名档 256MB 跑常驻服务很快吃满额度，磁盘休眠也照扣，额度一空机器就暂停。
source_url: https://thevibehosting.com/pricing
source: The Vibe Hosting 官方定价页（2026-10-16 更新，2026-12-26 核验）+ 官方条款（2026-12-10 更新，同页核验）+ 官网首页与 FAQ（2026-12-26 核验）
last_verified: '2026-12-26'
verified: true
draft: false
title_en: '[Global] The Vibe Hosting free containers: no signup, no card, $0.90 a month'
value_en: $0.90 of free credit every month (256MB container)
highlight_en: 'No signup, no phone and no card: one curl gets your agent a root Ubuntu container with an automatic HTTPS subdomain. $0.90 of credit a month, up to 256MB of RAM, two servers per network, sleeping after about 10 idle minutes with files kept.'
regions_en: '[Global] Containers run in gVisor sandboxes, operated by a solo developer in the Czech Republic, with no SLA'
conditions_en: The anonymous tier gives $0.90 of credit a month, at most 256MB of RAM per server, two servers per network, and sleep after about 10 idle minutes (RAM is not billed while asleep, disk still is); CPU up to 2 cores is free; disk is $0.25 per GB-month (20GB per server), egress $0.10/GB and RAM $0.005 per GB-hour while awake; free credit resets monthly and does not roll over, and servers pause when it runs out; one account per person, and extra accounts or extra verifications get the main one suspended too; outbound SMTP is blocked and the terms ban proxies, VPNs, tunnels, fleet probes, crawlers and SEO spam.
risk_en: 'A solo operator in the Czech Republic (@LadaHrbacek). The terms state no SLA and no uptime guarantee, and backups are best effort with no guarantee they can be restored, so keep your own copy of anything important. These are gVisor containers rather than a dedicated VPS, and the terms let the operator scan and inspect container contents. Hard limits: no using a server as a proxy, VPN endpoint, tunnel or exit node; no Tor or I2P, jump hosts, fleet agents such as nezha or komari, control panels such as BT/aaPanel, 1Panel, x-ui or 3x-ui, mass crawling, "2api" reverse proxies that turn third-party AI or SaaS accounts into a shared API, or SEO spam and doorway pages. A violation means suspension without a stated reason and the source network address barred from creating anonymous servers for 180 days. The 256MB anonymous tier fills up fast on an always-on service, disk keeps billing while a server sleeps, and servers pause once the credit is gone.'
body_en: 'A hosting service built for coding agents: the first API call creates the account and a root Ubuntu container with an HTTPS subdomain, no signup, no card and no phone. Billing is one credit balance rather than plans. Anonymous accounts get $0.90 of credit a month, up to 256MB of RAM, two servers per network, 2 free CPU cores and servers that sleep after about 10 minutes without traffic and wake within seconds with files and packages intact. Verifying with a phone, or with an email plus a one-off $1 payment that becomes credit, raises the grant to $2.25 a month, which covers a 512MB server running 24/7 (0.5GB x 720 hours x $0.005 = $1.80 of RAM plus about 1GB of disk), allows always-on servers, up to 2GB of RAM per server (4GB once you hold paid credit), unlimited servers and up to three custom domains per server with automatic HTTPS. Usage beyond the free credit is metered: RAM $0.005 per GB-hour only while awake, egress $0.10 per GB, disk $0.25 per GB-month billed around the clock including while asleep, CPU free. Free credit does not roll over, paid credit does, and servers pause after a short grace period once the balance is empty.'
steps_en:
- Have your agent run curl -sX POST https://thevibehosting.com/create (or fetch thevibehosting.com/SKILL.md and deploy), which returns root SSH, an https://xxx.thevibehosting.com subdomain and an api_key
- Put static files in /root/www; for an app, start it from /root/run.sh listening on port 80, and it is restarted if it crashes
- For an always-on server, verify the account by phone SMS, or by email plus a one-off $1 that becomes credit, which raises the grant to $2.25 a month, the RAM ceiling to 2GB and allows up to three custom domains
- Check balance and burn rate with GET /account/billing; free credit resets each month while purchased credit carries over
source_en: The Vibe Hosting official pricing page (updated 2026-10-16, checked 2026-12-26) plus the official terms (updated 2026-12-10, checked the same day) and the official homepage and FAQ (checked 2026-12-26)
---
给编程 agent 用的主机服务：第一次 API 调用就建好账号和一台 root Ubuntu 容器，附带 HTTPS 子域名，不用注册、不用绑卡、不用手机号。计费不是套餐制，而是一个美元额度池。匿名账号每月 $0.90 额度、单机内存最多 256MB、每个网络 2 台、2 核 CPU 免费，机器闲置约 10 分钟自动休眠，内存不再计费，下次有请求几秒内醒来，文件和装过的包都还在。验证账号——手机收短信，或用邮箱加一次性 $1（这 $1 全额变成额度）——额度升到每月 $2.25，正好够一台 512MB 机器 24/7 常开（0.5GB × 720 小时 × $0.005 = $1.80 内存，再加约 1GB 磁盘），同时解锁常开不休眠、单机内存上限 2GB（有付费额度后 4GB）、机器数量不限、每台可绑 3 个自有域名并自动签 HTTPS。超出免费额度的部分按实际用量计费：内存 $0.005/GB-小时（只在清醒时算）、出站 $0.10/GB、磁盘 $0.25/GB/月（休眠也照算）、CPU 免费。免费额度每月重置不累计，自己充的额度不会过期；余额用完后机器先暂停一小段宽限期再停。
