---
title: '[全球]Lightning AI：前10GB存储免费，1个免费CPU Studio'
url: lightning-ai-free-gpu-hours
category: ai
link: https://lightning.ai/pricing
domain: lightning.ai
brand: Lightning AI
value: 1 个免费 CPU Studio（存储前 10GB 免费）
value_num: 0
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: 免费档给 1 个 CPU Studio，浏览器里跑 VS Code / JupyterLab，免绑卡；存储只有前 10GB 免费，超出按 $0.10/GB/月 计费；免费 Studio 每 4 小时要重启一次，适合临时开发，不是常开 VPS
regions: '[全球] 浏览器里直接用；GPU 不在免费档内'
kyc_level: none
identity_requirement: email
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 免费档免绑卡，注册即可开 1 个 CPU Studio；存储只有前 10GB 免费，超出 $0.10/GB/月；免费档持久存储总上限官方两页不一致（定价页 50GB、计费 FAQ 200GB），以工作区实际显示为准；免费 Studio 每 4 小时重启一次；GPU 实例按小时计费，不在免费范围。
steps:
- 打开 lightning.ai 注册（邮箱即可，不用绑卡）
- 新建一个 Studio，选 CPU 实例
- 在浏览器里的 VS Code / JupyterLab 写代码，文件存在存储里（前 10GB 免费）
- 注意每 4 小时会重启一次，长任务先存 checkpoint
- 要 GPU 就得绑卡转付费，免费档不含 GPU
risk: 免费额度只有前 10GB 存储，不是整档 50GB 免费，超出按 $0.10/GB/月 计费；免费档持久存储总上限官方两页不一致（定价页写 50GB、计费 FAQ 写 200GB），以工作区实际显示为准；免费 Studio 每 4 小时强制重启，长任务会被打断，必须自己存进度；GPU 一律收费，不要把这条当成免费 GPU 时数；重启后环境会重置，依赖要重装或写进 setup 脚本。
source_url: https://lightning.ai/pricing
source: Lightning AI 官方定价页 2026-12-24 11:29 复读：对比表里四档的「Free storage」都是 10GB、免费档「Persistent storage limit」50GB（Pro 200GB）、「Additional storage Pay-as-you-go」，存储层一节写「Storage $0.10/GB-month」；免费档另有 1 个 4 小时重启的 Studio、免绑卡、GPU 按小时计费。Jun 12-24 拍板：免费存储只有前 10GB，50GB 是总上限；总上限两页口径不一致（定价页 50GB vs 计费 FAQ 200GB），已在风险行注明、以工作区为准。
last_verified: '2026-12-22'
verified: true
draft: false
title_en: 'Lightning AI: 1 free CPU Studio, first 10GB storage free'
value_en: One free CPU Studio (first 10GB of storage free)
highlight_en: The free tier gives one CPU Studio with VS Code and JupyterLab in the browser and needs no card; only the first 10GB of storage is free, beyond that it bills at $0.10/GB-month, and the free Studio restarts every 4 hours, so it suits short sessions rather than an always-on server
regions_en: '[Global] Runs in the browser; GPUs are not part of the free tier'
conditions_en: No card for the free tier, one CPU Studio per account; only the first 10GB of storage is free and beyond that it bills at $0.10/GB-month; the two official pages disagree on the total persistent-storage cap (50GB on the pricing page, 200GB in the billing FAQ), so follow what the workspace shows; the free Studio restarts every 4 hours; GPU instances are billed hourly and are not free.
risk_en: Only the first 10GB of storage is free, not the whole 50GB, and beyond that it bills at $0.10/GB-month; the two official pages disagree on the total cap (50GB on the pricing page, 200GB in the billing FAQ), so follow what the workspace shows; the free Studio restarts every 4 hours and long jobs get cut, so checkpoint your work; GPUs are always billed, so this is not free GPU hours; the environment resets on restart, so keep dependencies in a setup script.
body_en: 'Lightning AI is a browser-based development platform: a Studio is a container with VS Code or JupyterLab attached. The free tier gives one CPU Studio and needs no card, which is enough for small scripts, notebooks and course work. Storage is where the free tier stops being free: the comparison table lists 10GB of free storage on every plan, with additional storage at $0.10/GB-month, and the total persistent-storage cap is 50GB on the pricing page while the billing FAQ says 200GB, so check the workspace. The free Studio is also recycled every four hours, so anything long-running has to checkpoint and the environment resets. GPUs are billed hourly and are not part of the free tier, so treat this as a free dev box, not free GPU hours.'
steps_en:
- Sign up at lightning.ai with an email, no card needed
- Create a Studio on a CPU instance
- Work in the browser VS Code or JupyterLab; files persist in storage, with the first 10GB free
- Remember the free Studio restarts every 4 hours, so checkpoint long jobs
- GPUs need a card and a paid plan; the free tier has none
source_en: 'Lightning AI official pricing page (rechecked 22 December 2026: one free CPU Studio, 50GB persistent storage, restarts every 4 hours, no card; GPUs billed hourly). The earlier "5 credits on signup plus 25 with a card, about 50 GPU hours" wording could not be found on the official page and has been replaced.'
---
Lightning AI 是浏览器里的开发平台：一个 Studio 就是一个带 VS Code 或 JupyterLab 的容器。免费档给 1 个 CPU Studio，不用绑卡，写小脚本、跑 notebook、做课程作业都够用。存储才是免费档的边界：对比表里四档的「Free storage」都是 10GB，超出按 $0.10/GB-month 计费；持久存储总上限官方两页不一致，定价页写 50GB、计费 FAQ 写 200GB，以工作区实际显示为准。另外免费 Studio 每 4 小时被回收一次，长任务要自己存 checkpoint，环境也会重置。GPU 按小时计费，不在免费档内，所以这条是「免费开发机」，不是「免费 GPU 时数」。
