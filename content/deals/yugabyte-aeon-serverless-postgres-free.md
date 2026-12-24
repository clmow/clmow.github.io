---
title: '[全球]YugabyteDB Aeon免费Postgres：1集群1 vCPU/8 GiB'
url: yugabyte-aeon-serverless-postgres-free
category: cloud
link: https://docs.yugabyte.com/stable/yugabyte-cloud/cloud-quickstart/
domain: yugabyte.com
brand: YugabyteDB
value: 免费档：1 个 Serverless Postgres 集群，1 vCPU / 8 GiB
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: '官方文档写明：每个组织 1 个免费 Serverless Postgres 集群、1 vCPU / 8 GiB、免绑卡；2 vCPU / 16 GiB 是付费的 Medium 档，存储上限官方不给数字，以控制台为准'
regions: '[全球] 官方区域表含新加坡（AWS ap-southeast-1、Azure southeastasia、GCP asia-southeast1）；该表是 Aeon 整体区域表，Serverless 具体可选区域以创建向导为准'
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
conditions: '免费档每个组织 1 个 Serverless 集群，1 vCPU / 8 GiB，免绑卡；规格档位 Small 1 vCPU/8 GiB（正好等于免费额度）、Medium 2 vCPU/16 GiB、Large 4 vCPU/32 GiB，另有 Custom；选更大规格或再开集群要先建 billing profile 才让建；一个组织一个 Serverless 账户，第一次建集群时自动创建；存储上限官方页面没给数字，以控制台实际为准。'
steps:
- 用邮箱注册 YugabyteDB Aeon，点 Start free
- 首次建 Serverless 集群会自动创建组织的 Serverless 账户，按默认 Small 规格（1 vCPU / 8 GiB）建
- Network Access 里填自己机器的 IP 作 trusted address，别用 0.0.0.0/0
- 下载 credentials 文件保存好，用 psql 按控制台给的连接串连
risk: '官方 ToS：免费档账户连续 14 天不登录，Yugabyte 可以删除账户和里面的数据，这是第一风险；免费额度只有 1 个集群、1 vCPU / 8 GiB，选 Medium 2 vCPU/16 GiB 或加第二个集群就要建 billing profile 付费；存储上限官方页面没写数字，以控制台为准；数据库密码只在创建时下载的 credentials 文件里出现一次，控制台不再显示。'
source_url: https://docs.yugabyte.com/stable/yugabyte-cloud/serverless/
source: 'YugabyteDB 官方文档（2026-12-24 实读，四个页面原文一致）：「Serverless Postgres is free to start. The free tier includes one cluster per organization, with 1 vCPU and 8 GiB RAM.」（https://docs.yugabyte.com/stable/yugabyte-cloud/serverless/）；「The quickest way to get started with YugabyteDB Aeon is to create a free Serverless Postgres cluster (one per organization) with 1 vCPU and 8 GiB of memory. No credit card required.」（…/cloud-quickstart/）；「Small: 1 vCPU and 8 GiB. / Medium: 2 vCPU and 16 GiB. / Large: 4 vCPU and 32 GiB.」「Your organization gets one free cluster, with 1 vCPU and 8 GiB. If you choose a size larger than the free tier, or create more clusters, and the account has no billing profile, you are prompted to create one before the cluster is created.」（…/serverless/create-connect/）；「One free cluster per organization, with 1 vCPU and 8 GiB RAM」（…/yugabyte-cloud/）。区域表见 …/yugabyte-cloud/cloud-basics/create-clusters-overview/ 的 Cloud provider regions，AWS/Azure/GCP 均有 Singapore。ToS 见 https://trust.yugabyte.com/legal/aeon-terms-of-service/：「Yugabyte may delete any Free Tier account and Customer Data contained therein if Customer has not accessed its account for a period of 14 days」。四个页面均未出现存储数字。'
last_verified: '2026-12-24'
verified: true
draft: false
meta_desc: 'YugabyteDB Aeon 免费 Serverless Postgres：每个组织 1 个集群、1 vCPU / 8 GiB、免绑卡；2 vCPU / 16 GiB 属付费 Medium；免费账户 14 天不登录可能被删。'
title_en: 'YugabyteDB Aeon: free Postgres, 1 vCPU, 8 GiB'
value_en: 'Free tier: one Serverless Postgres cluster with 1 vCPU and 8 GiB'
highlight_en: 'The official docs state one free Serverless Postgres cluster per organization with 1 vCPU and 8 GiB, no credit card; 2 vCPU / 16 GiB is the paid Medium size, and the docs give no storage figure, so the console decides'
regions_en: '[Global] The official region table includes Singapore (AWS ap-southeast-1, Azure southeastasia, GCP asia-southeast1); that table covers Aeon as a whole, and the regions available to Serverless are what the create wizard offers'
conditions_en: 'The free tier is one Serverless cluster per organization with 1 vCPU and 8 GiB, no credit card; the size list is Small 1 vCPU/8 GiB (exactly the free allowance), Medium 2 vCPU/16 GiB, Large 4 vCPU/32 GiB, plus Custom; a larger size or a second cluster requires a billing profile first; one Serverless account per organization, created with your first cluster; the docs give no storage limit, so the console is the reference.'
risk_en: 'Official ToS: Yugabyte may delete a free-tier account and its data if it has not been accessed for 14 days, the first risk here; the free allowance is one cluster of 1 vCPU / 8 GiB, so Medium 2 vCPU/16 GiB or a second cluster needs a paid billing profile; the docs give no storage limit, so the console decides; the database password appears only in the credentials file downloaded at creation and the console never shows it again.'
body_en: 'YugabyteDB Aeon runs a managed PostgreSQL service called Serverless Postgres, and its docs state the free tier plainly: one cluster per organization with 1 vCPU and 8 GiB of RAM, and no credit card required. The size list starts at Small, which is exactly that free allowance of 1 vCPU and 8 GiB; Medium at 2 vCPU and 16 GiB, Large at 4 vCPU and 32 GiB, and Custom are paid, and choosing any of them or adding a second cluster prompts for a billing profile first. The docs give no storage figure, so the console is the reference. The main risk is not usage but absence: the terms of service say Yugabyte may delete a free-tier account and the data in it if the account has not been accessed for 14 days.'
steps_en:
- Sign up to YugabyteDB Aeon with an email address and click Start free
- Your first Serverless cluster creates the organization Serverless account; keep the default Small size of 1 vCPU and 8 GiB
- Add your own IP as a trusted address under Network Access rather than 0.0.0.0/0
- Download and keep the credentials file, then connect with psql using the string the console gives
---
YugabyteDB Aeon 的 Serverless Postgres 是托管 PostgreSQL 服务，官方文档把免费档写得很直白：每个组织 1 个集群，1 vCPU、8 GiB 内存，免绑卡。规格从 Small 起步，而 Small 正好就是 1 vCPU / 8 GiB 这个免费额度；Medium 的 2 vCPU / 16 GiB、Large 的 4 vCPU / 32 GiB 和 Custom 都要付费，选它们或者再开一个集群，都会先让你建 billing profile。存储上限官方页面没给数字，以控制台为准。真正的风险不是用量而是不用：服务条款写明，免费档账户连续 14 天没登录，Yugabyte 可以删掉账户和里面的数据。
