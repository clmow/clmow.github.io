---
title: '[全球]MOSS-Live-1.1已恢复收费：￥0.25/￥0.40每分钟'
url: moss-live-1-1-free
category: ai
link: https://platform.moss.cn/pricing
domain: moss.cn
brand: MOSS（模思智能）
brand_en: MOSS
value: '已恢复按分钟收费：语音 ¥0.25/分钟、视听 ¥0.40/分钟'
value_num: 0
cost: 需要充值
value_tier: low
utility: false
backlogged: false
highlight: '限时免费已经结束：实时交互恢复计费，语音 ¥0.25/分钟、视听 ¥0.40/分钟、语音待机 ¥0.05、视听待机 ¥0.08，会话内联网搜索 ¥0.02/次；2026-12-24 实读价格页已无「限时免费」标记'
regions: '[全球] platform.moss.cn，人民币计价；大陆手机号注册，海外用邮箱或 Google 登录，不强制实名'
cn_usable: 'yes'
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
end: '2026-12-24'
conditions: '隐私政策写明两条注册路子：大陆服务/页面用手机号加短信验证码，海外服务/页面用邮箱（也支持 Google 登录）；实名那条的原文是「当前不强制要求您进行身份证实名认证」，开放平台/API「暂不要求」个人或企业主体认证，这是官方现状而不是永久承诺；只走 WebSocket /v1/realtime，Chat Completions、Responses 等接口都不支持；同一用户最多同时保持 3 条连接；单次连接最长 60 分钟，从服务端返回 session_attached 起算，重连算新会话、独立计时；平台容量用满时可能开不了新会话；限免期间扣 0 积分、预占 ¥0。'
steps:
- 到活动页注册（大陆手机号，或邮箱 / Google 登录），在控制台建 API Key
- 服务端用 WebSocket 连 wss://api.mosi.cn/v1/realtime?model=moss-live-1.1，API Key 放 Authorization 握手头
- 连上后发 attach_session，收到 session_attached 再开始送音频（16kHz 单声道 PCM）；要画面就再开 camera / screen 的 video.state
- 语音与字幕从事件流里取；单条连接到 60 分钟就重连，同时最多 3 条
risk: '【已归档】2026-12-31 复核：官方定价页已改为按量计费；限时免费已结束，现在按分钟计费（2026-12-24 实读价格页已无「限时免费」标记）；语音活跃 ¥0.25/分钟、视听活跃 ¥0.40/分钟、语音待机 ¥0.05/分钟、视听待机 ¥0.08/分钟，会话内联网搜索 ¥0.02/次，不足一分钟按实际时长折算；只支持 /v1/realtime，每条连接 60 分钟；隐私政策写明输入输出用于模型训练。'
source_url: https://platform.moss.cn/pricing
source: 'MOSS 开放平台价格页 platform.moss.cn/pricing 2026-12-10 实读（实时交互·moss-live-1.1：语音通话 ¥0.25→¥0/分钟、视频通话 ¥0.40→¥0/分钟、语音待机 ¥0.05→¥0、视频待机 ¥0.08→¥0、联网搜索 ¥0.02→¥0/次，表头「限时免费」；「摄像头或屏幕任一路有效开启后按视频状态统计，两路同时开启只计一次」；站内横幅「MOSS API 限时 6 折优惠即将结束，预计于 12 月 14 日恢复原价计费」）+ 模型页 platform.moss.cn/docs/models/moss-live-1.1 同日实读（限时免费期间会话与 WebSearch 均 ¥0、不冻结额度预占 ¥0、计时从 session_attached 到 session.close、每人最多 3 条连接、单次连接 60 分钟、重连独立计时、平台容量满时可能无法开启新会话、仅 /v1/realtime 支持其余接口不支持、可锁定 14 种语言或自动识别、moss-live-1.0 自动映射 1.1、快照 moss-live-1.1-2026-12-03）+ 场景文档 platform.moss.cn/docs/scenarios/moss-live 同日实读（连接地址 wss://api.mosi.cn/v1/realtime?model=moss-live-1.1、Authorization 头带 API Key）+ 隐私政策 moss.cn/page/privacy-policy 同日实读（大陆服务用手机号、海外服务用邮箱注册、支持 Google 登录；「当前不强制要求您进行身份证实名认证」「当前开放平台/API服务暂不要求进行个人实名认证或企业主体认证」）｜2026-12-24 复读 platform.moss.cn/pricing（cache-busted）：实时交互表已恢复 ¥0.25/分钟（语音活跃）、¥0.40/分钟（视听活跃）、¥0.05（语音待机）、¥0.08（视听待机），联网搜索 ¥0.02/次，表头无「限时免费」，横幅只剩 MOSS-VL 12-21 恢复计费与 MOVA-1.1 限时免费（MOVA 不在本条范围）'
last_verified: '2026-12-31'
verified: true
draft: false
meta_desc: 'MOSS-Live-1.1 的限时免费已结束：实时交互恢复计费，语音 ¥0.25/分钟、视听 ¥0.40/分钟、联网搜索 ¥0.02/次，只走 WebSocket 实时接口。'
title_en: 'MOSS-Live-1.1 now bills: CNY 0.25 / 0.40 a minute'
value_en: 'Back to per-minute billing: CNY 0.25 a minute for voice, 0.40 for video'
highlight_en: 'The limited-time free run is over: realtime interaction bills again at CNY 0.25 a minute for voice and CNY 0.40 for video, standby at CNY 0.05 and 0.08, and in-session web search at CNY 0.02 a call; the pricing page read on 24 December 2026 no longer marks it free'
regions_en: '[Global] platform.moss.cn, priced in yuan; the privacy policy describes a mainland phone-number route and an email or Google sign-in route, and says real-name checks are not currently required'
conditions_en: 'The privacy policy sets out two routes: a phone number with an SMS code on mainland services and pages, and an email (Google sign-in also supported) on overseas services and pages; it says identity-card real-name verification is not currently required and that the open platform and API do not yet require personal or company verification, which is the current state rather than a promise; only the WebSocket endpoint /v1/realtime works, since Chat Completions and Responses are not supported; up to 3 connections per user at once; each connection runs 60 minutes at most, timed from session_attached, and a reconnection counts as a new session with its own clock; when platform capacity is full a new session may be refused; during the free period nothing is deducted and the hold is CNY 0.'
risk_en: '[Archived] Rechecked 2026-12-31: platform.moss.cn/pricing lists paid per-token rates; the listing itself notes that billing has resumed; The free run has ended and usage now bills per minute (the pricing page read on 24 December 2026 no longer carries the free marking): voice activity CNY 0.25 a minute, video activity CNY 0.40, voice standby CNY 0.05, video standby CNY 0.08, and in-session web search CNY 0.02 a call, with part minutes prorated; only /v1/realtime works and each connection stops at 60 minutes; the privacy policy uses inputs and outputs for training.'
body_en: 'MOSS-Live-1.1 is a realtime audio and video model for voice assistants, video questions and screen sharing, and its limited-time free run has ended: the pricing page read on 24 December 2026 lists realtime interaction at list price again, CNY 0.25 a minute for voice activity, CNY 0.40 for video activity, CNY 0.05 and 0.08 for standby and CNY 0.02 a call for in-session web search, with part minutes prorated. Only the WebSocket endpoint /v1/realtime at api.mosi.cn works, each user can hold 3 connections at once, and a connection lasts 60 minutes from session_attached. The entry stays up as a record of the offer and of what the product costs now.'
steps_en:
- Register at the offer page (mainland phone number, or email or Google sign-in) and create an API key in the console
- Connect from your server to wss://api.mosi.cn/v1/realtime?model=moss-live-1.1 with the key in the Authorization handshake header
- Send attach_session, wait for session_attached, then stream 16 kHz mono PCM audio; for video, enable camera or screen with video.state
- Read voice and transcript events; reconnect when a 60-minute connection ends, keeping at most 3 open
source_en: 'MOSS platform pricing page platform.moss.cn/pricing read 10 December 2026 (realtime interaction on moss-live-1.1: voice calls CNY 0.25 to 0 per minute, video calls CNY 0.40 to 0, voice standby CNY 0.05 to 0, video standby CNY 0.08 to 0, web search CNY 0.02 to 0 per call, all under a "free for a limited time" heading; camera or screen counting as video once; the site banner "MOSS API''s limited-time 40% off ends soon. List-price billing is expected to resume on December 14") + the model page platform.moss.cn/docs/models/moss-live-1.1 read the same day (sessions and web search at CNY 0 during the free period, no credit held and a CNY 0 hold, timing from session_attached to session.close, at most 3 connections per user, 60 minutes per connection, reconnection timed separately, a full platform may refuse new sessions, only /v1/realtime supported and every other endpoint marked unsupported, replies locked to one of 14 languages or detected automatically, moss-live-1.0 mapping to 1.1, snapshot moss-live-1.1-2026-12-03) + the scenario guide platform.moss.cn/docs/scenarios/moss-live read the same day (endpoint wss://api.mosi.cn/v1/realtime?model=moss-live-1.1 with the API key in the Authorization header) + the privacy policy at moss.cn/page/privacy-policy read the same day (phone number for mainland services, email for overseas, Google sign-in supported; no compulsory ID real-name check, and no real-name or corporate verification for the open platform or API for now)'
end_time: '00:00'
---

MOSS-Live-1.1 是 MOSS（模思智能）开放平台上的实时音视频模型，面向实时语音助手、视频问答和屏幕协作：实时收语音、摄像头画面和共享屏幕，流式回语音和文本，支持边听边说、自然打断、待机唤醒，也能在会话里调联网搜索。

这条页面留在归档里当记录：它在 2026-12-10 实读时是「限时免费」，语音通话、视频通话、待机与会话内联网搜索全部 ¥0；2026-12-24 复读价格页，实时交互已经恢复原价——语音活跃 ¥0.25/分钟、视听活跃 ¥0.40/分钟、语音待机 ¥0.05/分钟、视听待机 ¥0.08/分钟、会话内联网搜索 ¥0.02/次，表头也不再有「限时免费」。想用就按现在的价格算，别按免费的预期上量。
