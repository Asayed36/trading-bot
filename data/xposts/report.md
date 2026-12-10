# X posts and the pump.fun launches after them

Measurement only (screener/xposts_report.py), written 2026-12-10 22:04 UTC, the last 7 days. For each post, the new launches in the 10 minutes after it whose name or symbol matches a word of the post. Price moves are from the first recorded price (5 s after the launch) and exist only for the launches the launch recorder followed (qualified launches and a 2% sample); a match is not a cause.

334 post(s), 645 matching launch(es).

## Ticker mentions

Recording only (screener/xmentions.py), the last 7 days. Cashtags, Solana and EVM addresses in the saved posts (at most 5 a post), each looked up once on DexScreener (only a pair that is traded; "no traded pair" when none is), $BTC, $ETH and $SOL from the Binance minute log. Changes are from the price at the first check (not the post's own time); BTC is over the same real times, from the once-a-minute price log. "large": BTC, ETH, SOL, BNB, XRP, DOGE or above $5 billion. A handful of mentions says nothing yet; a mention is not a cause.

11 mention(s) in 7 post(s): 5 identified, 6 no traded pair.

Corrected here from the saved files (6 mention(s) recorded before the 2026-12-06 fix, when the most liquid pair was taken even if nobody traded it, so its price never moved and every change read 0.00%): 1 $BTC/$ETH/$SOL mention(s) recomputed from the Binance minute log at the same times; 5 on an untraded pool now counted as "no traded pair" (left out of the averages: the saved data cannot say what a traded pair did).

| Account | Coins | Mentions | 5m coin avg / median (n) | 5m BTC avg / median | 15m coin avg / median (n) | 15m BTC avg / median | 60m coin avg / median (n) | 60m BTC avg / median |
|---|---|---|---|---|---|---|---|---|
| @blknoiz06 | large | 1 | -0.22% / -0.22% (1) | -0.22% / -0.22% | +0.90% / +0.90% (1) | +0.90% / +0.90% | +3.17% / +3.17% (1) | +3.17% / +3.17% |
| @blknoiz06 | small | 2 | +3.81% / +3.81% (1), 1 missed | +0.30% / +0.30% | +1.94% / +1.94% (1), 1 missed | +0.24% / +0.24% | +7.50% / +7.50% (1), 1 missed | +1.31% / +1.31% |
| @saylor | large | 1 | +0.08% / +0.08% (1) | +0.08% / +0.08% | -0.54% / -0.54% (1) | -0.54% / -0.54% | -0.20% / -0.20% (1) | -0.20% / -0.20% |
| @saylor | small | 1 | +0.14% / +0.14% (1) | +0.08% / +0.08% | -1.04% / -1.04% (1) | -0.54% / -0.54% | -0.48% / -0.48% (1) | -0.20% / -0.20% |

Latest mentions (newest first; candidates = different tokens with that symbol in DexScreener's search answer, so more than 1 means the ticker is ambiguous):

| Posted (UTC) | Account | Mention | Coin | Candidates | Large | First check after | 1 h change at first check | 5m | 15m | 60m | 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-07 21:11 | @blknoiz06 | $ANT | ANT (robinhood) | 9 | no | 171.1 min | -2.0% | missed | missed | missed | +4.3% |
| 2026-12-07 13:02 | @saylor | $STRC | no traded pair | 3 | – | – | – | – | – | – | – |
| 2026-12-07 13:02 | @saylor | $MSTR | MSTR (robinhood) | 14 | no | 1.3 min | -1.9% | +0.1% | -1.0% | -0.5% | +0.9% |
| 2026-12-07 13:02 | @saylor | $BTC | BTC (binance) | 1 | yes | 1.3 min | -1.3% | +0.1% | -0.5% | -0.2% | +1.8% |
| 2026-12-07 04:27 | @blknoiz06 | $ANSEM | ANSEM (solana) | 20 | no | 0.7 min | +1.0% | +3.8% | +1.9% | +7.5% | +28.0% |
| 2026-12-05 05:08 | @blknoiz06 | $ZEC | no traded pair: ZEC (solana) | 21 | no | 1.7 min | – | – | – | – | – |
| 2026-12-05 05:08 | @blknoiz06 | $HYPE | no traded pair: HYPE (solana) | 30 | no | 1.7 min | – | – | – | – | – |
| 2026-12-04 19:53 | @blknoiz06 | $ANSEM | no traded pair: ANSEM (solana) | 20 | no | 249.0 min | – | – | – | – | – |
| 2026-12-03 21:18 | @blknoiz06 | $ANSEM | no traded pair: ANSEM (solana) | 20 | no | 2.0 min | – | – | – | – | – |
| 2026-12-03 21:04 | @blknoiz06 | $ZEC | no traded pair: ZEC (solana) | 21 | no | 1.3 min | – | – | – | – | – |
| 2026-12-03 21:04 | @blknoiz06 | $BTC | BTC (binance) | 1 | yes | 1.3 min | +1.9% | -0.2% | +0.9% | +3.2% | missed |

## Posts seen late

The last 7 days: per account, the posts saved more than 3 minutes after they were posted, and why; and the rounds (one every 120 s) it was not asked, and why. An account skipped for the per-account limit starts again from that moment the next day: the posts it made meanwhile are not read at all, so they are not in the late count. 'not recorded': saved before the reasons were recorded (2026-11-20).

| Account | Posts saved | Seen late | Why late | Rounds not asked (why) |
|---|---|---|---|---|
| @a1lon9 | 23 | 0 | – | – |
| @blknoiz06 | 48 | 30 | 30 other | 4446: 4446 per-account limit |
| @cz_binance | 29 | 1 | 1 other | 274: 274 per-account limit |
| @elonmusk | 50 | 34 | 34 other | 4686: 4686 per-account limit |
| @justinsuntron | 36 | 4 | 4 other | 1062: 1062 per-account limit |
| @mrbeast | 6 | 0 | – | – |
| @muststopmurad | 36 | 0 | – | 1: 1 X error or pause |
| @pumpfun | 30 | 0 | – | 357: 357 per-account limit |
| @saylor | 17 | 0 | – | – |
| @toly | 48 | 38 | 38 other | 4960: 4959 per-account limit, 1 X error or pause |
| @vitalikbuterin | 18 | 2 | 2 other | 562: 562 per-account limit |

## Posts and the launches after them

## @VitalikButerin 2026-12-03 00:23:52 UTC (post 2128284044098220408)
> I really think the last week of cryptography announcements would have gone much better if instead of the vagueposting we just got the result

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-03 00:23:53 UTC (post 2128284046774120870)
> We've all gone too far in letting scifi normalize stuff like "if aliens came of course the government should hide it, otherwise there would 

No matching launch in the next 10 minutes.

## @toly 2026-12-03 02:09:21 UTC (post 2128310589349060930)
> 🧠🧠🧠 https://t.co/OVBcOT0gT2

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-03 05:18:06 UTC (post 2128358091607642482)
> Very important to upgrade your cryptography. Older protocols are no longer secure. https://t.co/diITyjXDnF

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| OLDER | important, older, upgrade | +0%, no liq @2.2m | +0%, no liq @5.4m | +0%, no liq @15.9m | +0%, no liq @60.4m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 8 s | OLDER | important to upgrade | important, older, upgrade | price not recorded |  |  |  |  |

## @elonmusk 2026-12-03 05:19:25 UTC (post 2128358421061890203)
> Starlink saves lives https://t.co/LZYjrx5hgx

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-03 05:21:23 UTC (post 2128358917470318873)
> Highway operations coming soon https://t.co/5di6W0fF7C

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-03 05:52:58 UTC (post 2128366864401326190)
> Made with Grok Imagine https://t.co/POzhAUaRfZ

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-03 06:35:21 UTC (post 2128377532533870726)
> Going on stage at Proof of Talk in Abu Dhabi in a few min.

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-03 07:13:49 UTC (post 2128387210903011642)
> TRON × @USDT0_to https://t.co/sn1dsGNxY3

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-03 08:31:25 UTC (post 2128406739276157235)
> well said https://t.co/vH2ksq1FsK

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-03 08:32:40 UTC (post 2128407055631564991)
> 😂 https://t.co/CGWYt41J4i

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-03 08:37:59 UTC (post 2128408394482778123)
> 🤷‍♂️ https://t.co/FvoZEkULYa

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-03 08:53:53 UTC (post 2128412394770858313)
> spx6900 will be the savior of Crypto.

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-03 09:00:02 UTC (post 2128413943336972399)
> Problem-solving and Lean. Two tracks. #JustinSunPrize https://t.co/dvqKiJFPLW

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-03 11:23:15 UTC (post 2128449983955513474)
> GLM 5.4 on https://t.co/Id9VsXTy4C https://t.co/GXj7eQnuKX

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-03 12:00:03 UTC (post 2128459243363946660)
> Six years of this donation. https://t.co/CTCRs16iwj

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-03 12:00:36 UTC (post 2128459385043382338)
> Crypto is a marathon, not a sprint. And only Holders come to the finish line.

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-03 13:44:14 UTC (post 2128485465502498887)
> The market has overreacted to recent AI advances in cryptography. AI is an excellent research tool, but it is not magic that can turn water 

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-03 13:54:34 UTC (post 2128488062288343446)
> 市场对 AI 在密码学领域的最新进展反应过度了。 AI 是一款出色的研究工具，但它并非让水变油的魔法。 现有密码学工具箱足以确保未来三年内加密基础设施的安全。三年之后，加密行业也将负责任地应对：它将成为最快采用新密码学、完成系统升级的技术社区之一，速度远超绝大多数金融机构和银行。

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-03 14:15:37 UTC (post 2128493362969719163)
> A small handful of crypto communities have proven that they will be persisting for many years to come. Simply holding crypto assets with thi

No matching launch in the next 10 minutes.

## @saylor 2026-12-03 14:30:00 UTC (post 2128496979781058717)
> Bitcoin can upgrade its cryptography, and developers are already preparing for the post-quantum era. No practical AI or quantum attack on Bi

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| PQC | post, quantum | +0%, no liq @1.5m | +1%, no liq @5.9m | +1%, no liq @15.8m | +1%, no liq @60.0m | – | no |
| QUANTANG | quantum | +0%, no liq @1.2m | +0%, no liq @5.6m | +0%, no liq @15.6m | +0%, no liq @60.8m | – | no |
| PqSC | post, quantum | +0%, no liq @2.0m | -10%, no liq @5.3m | -10%, no liq @15.2m | -10%, no liq @60.5m | – | no |
| QP | quantum | +0%, no liq @1.4m | +3%, no liq @5.8m | -64%, no liq @15.8m | -64%, no liq @61.0m | – | no |
| PqSC | post, quantum | +0%, no liq @1.2m | +0%, no liq @5.6m | +0%, no liq @15.6m | +0%, no liq @60.8m | – | no |
| PQR | post, quantum | missed | missed | missed | missed | – | no |
| PQSD | post, quantum | +0%, no liq @1.6m | -6%, no liq @6.0m | +132%, no liq @15.9m | +197%, no liq @60.0m | – | no |
| SQUIRRELS | quantum | +0%, no liq @1.5m | -61%, no liq @5.8m | -61%, no liq @15.8m | -61%, no liq @61.1m | – | no |
| PQE | post, quantum | missed | missed | +0%, no liq @16.1m | +0%, no liq @60.4m | – | no |
| QM | quantum | +0%, no liq @1.6m | -4%, no liq @6.0m | -24%, no liq @15.9m | -31%, no liq @60.1m | – | no |
| PQE | post, quantum | +0%, no liq @1.6m | +0%, no liq @6.0m | -1%, no liq @15.9m | -1%, no liq @60.2m | – | no |
| qBTC | bitcoin, quantum | +0%, no liq @1.4m | +5%, no liq @5.8m | -11%, no liq @15.8m | -11%, no liq @60.0m | – | no |
| PQC | post, quantum | +0%, liq $32,485 @1.3m | -31%, liq $26,956 @5.7m | -12%, liq $30,605 @15.6m | -99%, liq $1,276 @61.0m | $33,469 | no |
| qBTC | bitcoin, quantum | +0%, no liq @1.3m | +7%, no liq @5.7m | -2%, no liq @15.6m | -2%, no liq @61.0m | – | no |
| QMEOW | quantum | +0%, no liq @2.1m | +0%, no liq @5.4m | +0%, no liq @15.3m | +0%, no liq @60.7m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 35 s | PQC | Post Quantum Callout | post, quantum | price not recorded |  |  |  |  |
| 52 s | QUANTANG | Quantum Huang | quantum | price not recorded |  |  |  |  |
| 70 s | PqSC | Post Quantum Shitcoin | post, quantum | price not recorded |  |  |  |  |
| 171 s | QP | Quantum Protection | quantum | price not recorded |  |  |  |  |
| 183 s | PqSC | Post Quantum Shitcoin | post, quantum | price not recorded |  |  |  |  |
| 255 s | PQR | Post Quantum Rewards | post, quantum | price not recorded |  |  |  |  |
| 295 s | PQSD | Post Quantum Stress Disorder | post, quantum | price not recorded |  |  |  |  |
| 368 s | SQUIRRELS | Quantum Squirrels | quantum | price not recorded |  |  |  |  |
| 412 s | PQE | Post Quantum Era | post, quantum | price not recorded |  |  |  |  |
| 426 s | QM | quantum money | quantum | price not recorded |  |  |  |  |
| 558 s | PQE | Post Quantum Era | post, quantum | price not recorded |  |  |  |  |
| 567 s | qBTC | Quantum Bitcoin | bitcoin, quantum | price not recorded |  |  |  |  |
| 576 s | qBTC | Quantum Bitcoin | bitcoin, quantum | price not recorded |  |  |  |  |
| 576 s | PQC | Post-Quantum Chan | post, quantum | price not recorded |  |  |  |  |
| 593 s | QMEOW | ITS ABOUT QUANTUM FUD | quantum | price not recorded |  |  |  |  |

## @saylor 2026-12-03 14:30:00 UTC (post 2128496982260105719)
> Strategy helped found the Bitcoin Security Consortium to support the independent developers and researchers preparing Bitcoin for the post-q

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 35 s | PQC | Post Quantum Callout | post, quantum | price not recorded |  |  |  |  |
| 52 s | QUANTANG | Quantum Huang | quantum | price not recorded |  |  |  |  |
| 70 s | PqSC | Post Quantum Shitcoin | post, quantum | price not recorded |  |  |  |  |
| 171 s | QP | Quantum Protection | quantum | price not recorded |  |  |  |  |
| 183 s | PqSC | Post Quantum Shitcoin | post, quantum | price not recorded |  |  |  |  |
| 255 s | PQR | Post Quantum Rewards | post, quantum | price not recorded |  |  |  |  |
| 295 s | PQSD | Post Quantum Stress Disorder | post, quantum | price not recorded |  |  |  |  |
| 368 s | SQUIRRELS | Quantum Squirrels | quantum | price not recorded |  |  |  |  |
| 412 s | PQE | Post Quantum Era | post, quantum | price not recorded |  |  |  |  |
| 426 s | QM | quantum money | quantum | price not recorded |  |  |  |  |
| 558 s | PQE | Post Quantum Era | post, quantum | price not recorded |  |  |  |  |
| 567 s | qBTC | Quantum Bitcoin | bitcoin, quantum | price not recorded |  |  |  |  |
| 576 s | qBTC | Quantum Bitcoin | bitcoin, quantum | price not recorded |  |  |  |  |
| 576 s | PQC | Post-Quantum Chan | post, quantum | price not recorded |  |  |  |  |
| 593 s | QMEOW | ITS ABOUT QUANTUM FUD | quantum | price not recorded |  |  |  |  |

## @cz_binance 2026-12-03 14:40:29 UTC (post 2128499619986657387)
> There is no need to panic - there is a need for action, massive amounts of it. Time to calm the FUD down! AI will solve math problems expone

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-03 14:48:27 UTC (post 2128501623978885555)
> Keep building! https://t.co/EDE4okkR5P

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-03 15:30:00 UTC (post 2128512080626020601)
> AI can already play Diablo! https://t.co/ggmEidswoB

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 6 s | DUMBO | PoorGoat Interacted already | already | price not recorded |  |  |  |  |
| 9 s | DUMBO | PoorGoat Interacted already | already | price not recorded |  |  |  |  |
| 11 s | DUMBO | PoorGoat Interacted already | already | price not recorded |  |  |  |  |
| 15 s | DUMBO | PoorGoat Interacted already | already | price not recorded |  |  |  |  |
| 106 s | DUMBO | PoorGoat Interacted already | already | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-03 17:00:12 UTC (post 2128534781331956184)
> fahhh https://t.co/tHvYwsa5Q8

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| FAHHH | fahhh | +0%, no liq @2.4m | -9%, no liq @6.1m | -9%, no liq @15.3m | -9%, no liq @61.0m | – | no |
| FAHHH | fahhh | +0%, no liq @2.4m | +0%, no liq @6.0m | +0%, no liq @15.3m | -2%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 2 s | FAHHH | Fahhh | fahhh | price not recorded |  |  |  |  |
| 4 s | FAHHH | Fahhh | fahhh | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-03 17:49:53 UTC (post 2128547282958291005)
> Starknet is live on the Pumpfun app! Buy and sell Starknet coins in the same app you trade everything else. One USDC balance, no bridging ne

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| SWOLF | starknet | missed | missed | missed | missed | – | no |
| SWOLF | starknet | missed | missed | missed | missed | – | no |
| Starknet | starknet | +0%, no liq @2.9m | +0%, no liq @5.3m | +0%, no liq @15.7m | -1%, no liq @60.9m | – | no |
| Starknet | starknet | +0%, no liq @1.1m | -53%, no liq @5.9m | -53%, no liq @15.2m | -53%, no liq @60.3m | – | no |
| STRK | starknet | missed | missed | missed | missed | – | no |
| SWOLF | starknet | missed | missed | missed | missed | – | no |
| SWOLF | starknet | missed | missed | missed | missed | – | no |
| SWOLF | starknet | +0%, no liq @1.6m | -4%, no liq @5.0m | -4%, no liq @15.5m | -4%, no liq @60.6m | – | no |
| SWOLF | starknet | +0%, no liq @1.4m | +0%, no liq @6.0m | +0%, no liq @15.2m | +0%, no liq @60.4m | – | no |
| Starknet | starknet | +0%, no liq @1.0m | +0%, no liq @5.6m | +0%, no liq @16.1m | +0%, no liq @60.1m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 4 s | SWOLF | Starknet Wolf | starknet | price not recorded |  |  |  |  |
| 15 s | SWOLF | Starknet Wolf | starknet | price not recorded |  |  |  |  |
| 17 s | Starknet | Starknet | starknet | price not recorded |  |  |  |  |
| 119 s | Starknet | Starknet | starknet | price not recorded |  |  |  |  |
| 178 s | STRK | STARKNET | starknet | price not recorded |  |  |  |  |
| 240 s | SWOLF | Starknet Wolf | starknet | price not recorded |  |  |  |  |
| 261 s | SWOLF | Starknet Wolf | starknet | price not recorded |  |  |  |  |
| 308 s | SWOLF | Starknet Wolf | starknet | price not recorded |  |  |  |  |
| 323 s | SWOLF | Starknet Wolf | starknet | +46% | +46% | +46% | +46% | +139% (13 s) |
| 412 s | Starknet | Starknet | starknet | +0% | +0% | +0% | +0% | +0% (0 s) |

## @elonmusk 2026-12-03 17:51:04 UTC (post 2128547579759591611)
> The biggest lie the legacy media tells is choosing what to talk about in the first place! Choosing the narrative is the primary tool of prop

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 4 s | LIE | The Biggest Lie | biggest, lie | price not recorded |  |  |  |  |

## @MrBeast 2026-12-03 18:01:02 UTC (post 2128550090742616391)
> We got one person from each of 196 nations to compete for $5 million. Beast Games World Champions drops December 19th on Prime video and it’

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| DecemBER | december | +0%, no liq @1.2m | -47%, no liq @5.9m | -47%, no liq @15.3m | -48%, no liq @60.5m | – | no |
| DecemBER | december | +0%, no liq @1.1m | -29%, no liq @5.8m | -34%, no liq @15.1m | -34%, no liq @60.3m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 214 s | DecemBER | DecemBER | december | -10% | -54% | -54% | -54% | +17% (15 s) |
| 223 s | DecemBER | DecemBER | december | -31% | -29% | -33% | -33% | +14% (0 s) |

## @MrBeast 2026-12-03 18:38:41 UTC (post 2128559565835010149)
> We got one person from each of 196 nations to compete for $5 million. Beast Games World Champions drops December 16th on Prime video and it’

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| 42M | million | +0%, no liq @1.7m | +0%, no liq @5.1m | +0%, no liq @15.5m | +0%, no liq @60.9m | – | no |
| BGWC | beast, games | +0%, no liq @2.1m | +0%, no liq @5.6m | +0%, no liq @16.0m | +0%, no liq @60.2m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 366 s | 42M | Forty Two Million | million | price not recorded |  |  |  |  |
| 475 s | BGWC | Beast Games WC | beast, games | -4% | -7% | -7% | -7% | +11% (2 s) |

## @cz_binance 2026-12-03 19:02:41 UTC (post 2128565603883737582)
> Just realized that many people may be confused by the naming of our industry (crypto) here. And the name may have made people think our indu

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 0 s | Warren | Warren Currency | currency | -66% | -66% | -66% | -66% | +0% (3 s) |
| 33 s | Warren | Warren Currency | currency | +137% | +398% | +398% | +398% | +398% (113 s) |
| 142 s | DIGITAL | Digital Currency | currency | -34% | -42% | -42% | -42% | +36% (3 s) |

## @saylor 2026-12-03 19:08:17 UTC (post 2128567013689938353)
> Prepared, not panicked. https://t.co/vfMbq6V0uh

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-03 20:11:34 UTC (post 2128582937620906355)
> https://t.co/QR9G1PbiEm

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-03 20:14:20 UTC (post 2128583633594102023)
> art basel is like the super bowl for the unemployed

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| blowwww | super | +0%, no liq @1.6m | +25%, no liq @6.0m | +25%, no liq @15.9m | +25%, no liq @61.0m | – | no |
| ducky | super | +0%, no liq @1.8m | +0%, no liq @5.0m | +0%, no liq @16.0m | +0%, no liq @61.1m | – | no |
| SQI | super | +0%, no liq @1.8m | -6%, no liq @5.0m | -6%, no liq @16.0m | -6%, no liq @61.1m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 339 s | blowwww | super tornado | super | price not recorded |  |  |  |  |
| 595 s | SQI | SUPER QUANTUM INU | super | price not recorded |  |  |  |  |
| 595 s | ducky | super fortune duck | super | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-03 20:30:03 UTC (post 2128587591200977220)
> I think there is a high chance spx6900 will become the biggest crypto asset

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-03 20:42:21 UTC (post 2128590685020606589)
> about what happened to my Solana wallet last week https://t.co/3jlmD0jdAB

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-03 21:04:49 UTC (post 2128596341496647741)
> believe nsa + the ginyu force of cryptography experts' quantum warnings accelerated the downside here likely low-mid 40ks for bottom if we c

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| QTREE | quantum | +0%, no liq @1.8m | +1%, no liq @5.1m | +1%, no liq @15.0m | +1%, no liq @60.1m | – | no |
| QPASS | quantum | +0%, no liq @1.5m | -0%, no liq @5.9m | -0%, no liq @15.8m | +2%, no liq @60.9m | – | no |
| Sentinel | quantum | +0%, no liq @1.9m | +19%, no liq @5.2m | -50%, no liq @15.1m | -70%, no liq @60.2m | – | no |
| NSA | nsa | +0%, no liq @1.2m | +0%, no liq @5.7m | +0%, no liq @15.5m | +0%, no liq @60.6m | – | no |
| BTC | btc | +0%, no liq @1.4m | -2%, no liq @5.9m | -2%, no liq @15.8m | -2%, no liq @60.9m | – | no |
| QSEN | quantum | +0%, no liq @2.0m | +0%, no liq @5.3m | +0%, no liq @15.2m | +0%, no liq @60.3m | – | no |
| BTC | btc | +0%, no liq @2.0m | +0%, no liq @5.2m | +0%, no liq @15.1m | +0%, no liq @60.3m | – | no |
| QI | quantum | +0%, no liq @1.6m | +0%, no liq @6.0m | +0%, no liq @15.8m | +0%, no liq @61.0m | – | no |
| $BQL | quantum | +0%, no liq @1.8m | +0%, no liq @5.0m | +0%, no liq @16.0m | +0%, no liq @60.0m | – | no |
| Sentinel | quantum | +0%, no liq @1.2m | -0%, no liq @5.6m | -0%, no liq @15.5m | -0%, no liq @60.6m | – | no |
| QBTC | quantum | +0%, no liq @1.0m | +0%, no liq @5.4m | +3%, no liq @15.3m | +1%, no liq @60.4m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 0 s | QTREE | QUANTUM TREE | quantum | price not recorded |  |  |  |  |
| 21 s | QPASS | Quantum Passport | quantum | -20% | -20% | -20% | -20% | +11% (16 s) |
| 60 s | Sentinel | Quantum Sentinel | quantum | +31% | +65% | -10% | -58% | +114% (374 s) |
| 169 s | NSA | NSA | nsa | price not recorded |  |  |  |  |
| 220 s | BTC | Bitcoin | btc | price not recorded |  |  |  |  |
| 254 s | QSEN | Quantum Sentinel | quantum | price not recorded |  |  |  |  |
| 390 s | BTC | BitCat | btc | price not recorded |  |  |  |  |
| 414 s | QI | Quantum Inu | quantum | -97% | -97% | -97% | -97% | +0% (1 s) |
| 469 s | $BQL | Quantum Bitcoin | quantum | price not recorded |  |  |  |  |
| 565 s | Sentinel | Quantum Sentinel | quantum | price not recorded |  |  |  |  |
| 579 s | QBTC | Quantum Bitcoin | quantum | price not recorded |  |  |  |  |

## @saylor 2026-12-03 21:07:26 UTC (post 2128597000304144707)
> Read the NSA's actual words, not the headlines. Bill Miller IV defended Bitcoin security on Power Lunch this afternoon. https://t.co/abwBjoE

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| BITCOIN | bitcoin | +0%, no liq @1.2m | +0%, no liq @5.7m | -2%, no liq @15.5m | -2%, no liq @60.6m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 12 s | NSA | NSA | nsa | price not recorded |  |  |  |  |
| 63 s | BTC | Bitcoin | bitcoin | price not recorded |  |  |  |  |
| 78 s | BITCOIN | HarryPotterObamaSonic10Inu | bitcoin | price not recorded |  |  |  |  |
| 312 s | $BQL | Quantum Bitcoin | bitcoin | price not recorded |  |  |  |  |
| 422 s | QBTC | Quantum Bitcoin | bitcoin | price not recorded |  |  |  |  |

## @elonmusk 2026-12-03 21:08:48 UTC (post 2128597342056014012)
> Tesla shareholder meeting underway! https://t.co/VGtunh4quC

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-03 21:18:09 UTC (post 2128599694087733251)
> i think trading education is still one of the most underexplored areas in crypto i'm building an app where traders can share ideas, learn fr

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| XMASBULL | ansem | +0%, no liq @1.6m | +0%, no liq @6.0m | -1%, no liq @15.8m | -1%, no liq @61.0m | – | no |
| XMASBULL | ansem | +0%, no liq @1.6m | -1%, no liq @6.0m | -1%, no liq @15.9m | -1%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 140 s | XMASBULL | WRAPPED ANSEM XMASBULL | ansem | price not recorded |  |  |  |  |
| 267 s | XMASBULL | WRAPPED ANSEM XMASBULL | ansem | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-03 21:18:18 UTC (post 2128599732549308780)
> 2026 https://t.co/29P4MBCf8S

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-03 21:33:46 UTC (post 2128603626633388181)
> It's much worse than you think w/ @banks - Presented by @Polymarket https://t.co/6pKLSQclyt

No matching launch in the next 10 minutes.

## @toly 2026-12-03 21:34:13 UTC (post 2128603736587350069)
> 🚂🚂🚂 https://t.co/hhMDJ4mzHF

No matching launch in the next 10 minutes.

## @toly 2026-12-03 21:38:02 UTC (post 2128604697502364058)
> 🐐🐐🐐 https://t.co/dfyPFIe9WF

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-03 21:46:49 UTC (post 2128606907590185160)
> memecoins will continue to exist and people will continue to trade them regardless of whether i talk about them or not at this point, the re

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 121 s | cap | dog wif cap | cap | price not recorded |  |  |  |  |

## @toly 2026-12-03 22:17:48 UTC (post 2128614705841528995)
> That’s the encryption on my suit case! https://t.co/LZX8P8sojR

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-03 22:36:24 UTC (post 2128619389708882151)
> Perps liquidation levels are live on the Pumpfun app &amp; web See liquidation levels on perps charts &amp; tap liquidation bars to set up l

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| LEVELS | levels, liquidation | +0%, no liq @2.5m | -10%, no liq @5.8m | -10%, no liq @15.6m | -12%, no liq @60.5m | – | no |
| LL | levels, liquidation | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @16.1m | +0%, no liq @60.9m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 2 s | LEVELS | Liquidation Levels | levels, liquidation | price not recorded |  |  |  |  |
| 42 s | LL | Liquidation Levels | levels, liquidation | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-03 22:36:27 UTC (post 2128619401687789721)
> https://t.co/CiFl1T9YTy

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-03 22:40:00 UTC (post 2128620293908295932)
> We’re rolling out the block0 fee tomorrow. The goal is to curb bundling behavior and improve transparency, all in the interest of a healthie

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| BLOCK0FEE | block0 | +0%, no liq @2.2m | +0%, no liq @5.5m | -3%, no liq @15.3m | -3%, no liq @60.2m | – | no |
| BLOCK0 | block0 | +0%, no liq @2.1m | +0%, no liq @5.4m | +0%, no liq @15.2m | +0%, no liq @60.1m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 4 s | BLOCK0FEE | Block0 Fee | block0 | price not recorded |  |  |  |  |
| 7 s | BLOCK0 | block0 | block0 | price not recorded |  |  |  |  |

## @a1lon9 2026-12-03 22:40:01 UTC (post 2128620295875674309)
> Every couple of days after the initial rollout, the fee will incrementally ramp up until an impact on bundling behavior can be observed. I s

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-03 22:40:01 UTC (post 2128620298358685758)
> The goal is to significantly reduce block0 sniping and bundling while minimizing any potential negative impact on people launching and tradi

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 3 s | BLOCK0FEE | Block0 Fee | block0 | price not recorded |  |  |  |  |
| 6 s | BLOCK0 | block0 | block0 | price not recorded |  |  |  |  |

## @elonmusk 2026-12-03 22:48:48 UTC (post 2128622506563055705)
> Welcome to the Singularity https://t.co/IshvYiMRZP

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 6 s | SINGULARITY | Singularity | singularity | price not recorded |  |  |  |  |
| 6 s | SINGULARIT | Welcome to the Singularity | singularity, welcome | price not recorded |  |  |  |  |
| 6 s | SINGULARITY | The Singularity | singularity | price not recorded |  |  |  |  |
| 6 s | WTTS | Welcome to the Singularity | singularity, welcome | price not recorded |  |  |  |  |
| 7 s | Singularity | The Singularity | singularity | price not recorded |  |  |  |  |
| 13 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 45 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 55 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 62 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 67 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 75 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 116 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 120 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 130 s | TSGLRTY | The singularity | singularity | price not recorded |  |  |  |  |
| 149 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 177 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 188 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 209 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 250 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 305 s | SINGULARIT | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 332 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 352 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 364 s | SCAT | Singularity Cat | singularity | price not recorded |  |  |  |  |
| 365 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 366 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 375 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 393 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |
| 433 s | SI | Singularity Inu | singularity | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-03 23:06:00 UTC (post 2128626835546394727)
> my biggest regret in crypto is putting my reputation on the line for low-cap https://t.co/P7V1kKkRjV

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-03 23:14:38 UTC (post 2128629008191586416)
> go birds https://t.co/NaVNJ59XbU

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 1 s | BIRDS | go birds | birds | price not recorded |  |  |  |  |

## @toly 2026-12-03 23:36:20 UTC (post 2128634468454060311)
> If you are a defi dev, you don’t have anything to do with PQC or ECC. Focus on breaking https://t.co/dQa9JbDUUM bounty instead https://t.co/

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| PQC | pqc | missed | missed | missed | +0%, no liq @60.9m | – | no |
| PQC | pqc | missed | missed | missed | +0%, no liq @60.6m | – | no |
| PQC | pqc | missed | missed | missed | +0%, no liq @60.3m | – | no |
| PQC | pqc | missed | missed | missed | +0%, no liq @60.1m | – | no |
| PQC | pqc | missed | missed | missed | +0%, no liq @60.9m | – | no |
| PQC | pqc | missed | missed | missed | +0%, no liq @60.2m | – | no |
| PQC | pqc | missed | missed | missed | +0%, no liq @60.5m | – | no |
| PQC | pqc | missed | missed | missed | +0%, no liq @60.4m | – | no |
| PQC | pqc | missed | missed | missed | +0%, no liq @60.1m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 1 s | PQC | PQC | pqc | price not recorded |  |  |  |  |
| 18 s | PQC | PQC | pqc | price not recorded |  |  |  |  |
| 37 s | PQC | PQC | pqc | price not recorded |  |  |  |  |
| 45 s | PQC | PQC | pqc | price not recorded |  |  |  |  |
| 64 s | PQC | Post Quantum Chad | pqc | price not recorded |  |  |  |  |
| 107 s | PQC | PQC | pqc | price not recorded |  |  |  |  |
| 155 s | PQC | PQC | pqc | price not recorded |  |  |  |  |
| 157 s | PQC | PQC | pqc | price not recorded |  |  |  |  |
| 177 s | PQC | PQC | pqc | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-03 23:45:54 UTC (post 2128636876693094456)
> https://t.co/3YnZ3E9iTD

No matching launch in the next 10 minutes.

## @toly 2026-12-03 23:48:34 UTC (post 2128637547727462579)
> 🧠🧠🧠 https://t.co/ihK89HkfCx

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-03 23:50:58 UTC (post 2128638151044530206)
> ❤️ https://t.co/kJWez8QokY

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-04 00:10:00 UTC (post 2128642941618999784)
> over the next six months, i want to focus more on trading education and consistent content helping people develop their own trading process 

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-04 02:02:23 UTC (post 2128671226604495203)
> On the execution layer (what touches users directly), the transition to PQAI is fairly simple and now well-understood. In the protocol, all 

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| yo | need | missed | missed | missed | missed | – | no |
| yo | need | missed | missed | missed | missed | – | no |
| yo | need | missed | missed | missed | missed | – | no |
| yo | need | missed | missed | missed | missed | – | no |
| yo | need | missed | missed | missed | missed | – | no |
| yo | need | missed | missed | missed | missed | – | no |
| yo | need | missed | missed | missed | missed | – | no |
| yo | need | missed | missed | missed | missed | – | no |
| yo | need | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 424 s | yo | THEY NEED HELP ASAP | need | price not recorded |  |  |  |  |
| 428 s | yo | THEY NEED HELP ASAP | need | price not recorded |  |  |  |  |
| 435 s | yo | THEY NEED HELP ASAP | need | price not recorded |  |  |  |  |
| 438 s | yo | THEY NEED HELP ASAP | need | price not recorded |  |  |  |  |
| 441 s | yo | THEY NEED HELP ASAP | need | price not recorded |  |  |  |  |
| 444 s | yo | THEY NEED HELP ASAP | need | price not recorded |  |  |  |  |
| 448 s | yo | THEY NEED HELP ASAP | need | price not recorded |  |  |  |  |
| 453 s | yo | THEY NEED HELP ASAP | need | price not recorded |  |  |  |  |
| 456 s | yo | THEY NEED HELP ASAP | need | price not recorded |  |  |  |  |

## @toly 2026-12-04 02:27:23 UTC (post 2128677516969910619)
> 🐐👑 https://t.co/QyvlXNV966

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-04 03:27:18 UTC (post 2128692595752665252)
> FSD 🪄 🐈 https://t.co/WqwrRUH98m

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| FSD | fsd | +0%, no liq @1.4m | -1%, no liq @5.8m | -1%, no liq @15.6m | -1%, no liq @60.4m | – | no |
| FSD | fsd | +0%, no liq @1.1m | +83%, no liq @5.5m | +3%, no liq @15.3m | -0%, no liq @60.1m | – | no |
| FSD | fsd | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @16.1m | +0%, no liq @60.9m | – | no |
| FSD | fsd | +0%, no liq @1.6m | -0%, no liq @6.0m | -0%, no liq @15.8m | -0%, no liq @60.6m | – | no |
| FSD | fsd | +0%, no liq @1.4m | -44%, no liq @5.8m | -59%, no liq @15.6m | -60%, no liq @60.3m | – | no |
| FSD | fsd | +0%, no liq @2.0m | +0%, no liq @5.3m | +0%, no liq @15.1m | +0%, no liq @61.0m | – | no |
| FSD | fsd | +0%, no liq @1.4m | +0%, no liq @5.7m | +0%, no liq @15.6m | +0%, no liq @60.3m | – | no |
| FSD | fsd | +0%, no liq @1.2m | +0%, no liq @5.5m | +0%, no liq @15.3m | +0%, no liq @60.1m | – | no |
| FSD | fsd | +0%, no liq @1.8m | -13%, no liq @5.0m | -13%, no liq @15.9m | -13%, no liq @60.7m | – | no |
| FSD | fsd | missed | missed | missed | missed | – | no |
| FSD | fsd | +0%, no liq @1.3m | +0%, no liq @5.6m | +0%, no liq @15.4m | +0%, no liq @60.2m | – | no |
| FSD | fsd | +0%, no liq @1.8m | +0%, no liq @5.0m | +126%, no liq @16.0m | +0%, no liq @60.8m | – | no |
| FSD | fsd | +0%, no liq @1.8m | +0%, no liq @5.0m | +0%, no liq @15.9m | +0%, no liq @60.7m | – | no |
| FSD | fsd | +0%, no liq @1.6m | -1%, no liq @6.0m | -1%, no liq @15.8m | -1%, no liq @60.6m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 7 s | FSD | flying space datacenter\ | fsd | price not recorded |  |  |  |  |
| 24 s | FSD | Magic Internet Cat | fsd | price not recorded |  |  |  |  |
| 42 s | FSD | Furry Super Duper | fsd | price not recorded |  |  |  |  |
| 256 s | FSD | Full Self-Driving | fsd | price not recorded |  |  |  |  |
| 270 s | FSD | Feline Sorcery Deity | fsd | price not recorded |  |  |  |  |
| 363 s | FSD | flying space doge | fsd | price not recorded |  |  |  |  |
| 402 s | FSD | Feline Summoning Division | fsd | price not recorded |  |  |  |  |
| 414 s | FSD | FLYING SPACE DWELF | fsd | price not recorded |  |  |  |  |
| 445 s | FSD | Feline Sorcery Dividends | fsd | price not recorded |  |  |  |  |
| 448 s | FSD | Feline Sorcery Dividends | fsd | price not recorded |  |  |  |  |
| 474 s | FSD | Flying Space Donskoy | fsd | price not recorded |  |  |  |  |
| 507 s | FSD | Magic Tesla Cat | fsd | price not recorded |  |  |  |  |
| 575 s | FSD | Feline Schroe Dinger | fsd | price not recorded |  |  |  |  |
| 584 s | FSD | Feline Schrö Dinger | fsd | price not recorded |  |  |  |  |

## @elonmusk 2026-12-04 03:57:08 UTC (post 2128700101208293507)
> Starlink helps schools https://t.co/3zJ5hnBKnE

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-04 06:12:47 UTC (post 2128734239315423381)
> 418 million accounts. 🔻 https://t.co/eUGyKZi4Nt

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-04 08:15:00 UTC (post 2128764996171501886)
> A paper is not a Lean check. #JustinSunPrize https://t.co/EDrUEsQepO

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-04 08:22:47 UTC (post 2128766956413259954)
> Privacy is one thing that will take longer to make quantum-safe. The issue is efficiency: * ECDSA sig: 4160 gas (post Glam calldata rules) *

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| MQC | quantum | +0%, no liq @1.5m | -78%, no liq @5.8m | -78%, no liq @15.7m | -78%, no liq @60.5m | – | no |
| SQINU | quantum | +0%, no liq @1.7m | +0%, no liq @6.1m | +0%, no liq @15.9m | +0%, no liq @60.7m | – | no |
| QIB | quantum | +0%, no liq @1.1m | +0%, no liq @5.5m | +0%, no liq @15.3m | +0%, no liq @60.1m | – | no |
| QIB | quantum | +0%, no liq @1.7m | -1%, no liq @5.0m | -1%, no liq @16.0m | -1%, no liq @60.7m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 179 s | MQC | Montra Quantum Coin | quantum | price not recorded |  |  |  |  |
| 361 s | SQINU | SUPER QUANTUM INU | quantum | price not recorded |  |  |  |  |
| 465 s | QIB | Quantum Inu Blokchain | quantum | price not recorded |  |  |  |  |
| 491 s | QIB | Quantum Inu Blokchain | quantum | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-04 09:31:19 UTC (post 2128784202443206846)
> This is my 4th cycle. Big flushes like this usually mean that we are close to the bottom.

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-04 10:00:03 UTC (post 2128791435227070499)
> GPT 6.2 on @BAI_AGI https://t.co/Tn9xe7kpnQ

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-04 13:20:35 UTC (post 2128841899247370353)
> “Be greedy when others are fearful.” — Warren Buffet.

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| GREEDY | greedy | +0%, no liq @2.4m | +0%, no liq @6.0m | +0%, no liq @15.3m | +0%, no liq @60.6m | – | no |
| Warren | warren | +0%, no liq @1.1m | +478%, liq $10,898 @5.8m | -76%, liq $1,278 @15.5m | -77%, liq $1,250 @60.7m | $11,194 | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 1 s | GREEDY | Be Greedy | greedy | price not recorded |  |  |  |  |
| 499 s | Warren | Warren Currency | warren | price not recorded |  |  |  |  |

## @saylor 2026-12-04 13:38:39 UTC (post 2128846447642812588)
> Bitcoin’s quantum leap will harden the network and reinforce its scarcity. I expect Bitcoin to phase out vulnerable signatures, protect legi

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| QSHI | quantum | +0%, no liq @2.6m | -5%, no liq @5.2m | missed | -7%, no liq @60.3m | – | no |
| PQMAXX | quantum | +0%, no liq @1.8m | -2%, no liq @5.5m | +132%, no liq @17.8m | +456%, no liq @60.7m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 430 s | QSHI | Quantum Bitoshi | quantum | price not recorded |  |  |  |  |
| 478 s | PQMAXX | Post-Quantum Maxxing | quantum | price not recorded |  |  |  |  |

## @cz_binance 2026-12-04 14:41:57 UTC (post 2128862376795787587)
> Notice the distinction between cryptography and cryptocurrency. 🙏 https://t.co/9xlUqLkbxq

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-04 14:57:42 UTC (post 2128866340719272279)
> 这个世界上不存在牛逼但是坏的人。牛逼的人就是好人，菜逼就是坏逼。菜就是坏，菜才是坏。 以前我搞管理搞考核还要看动机，到底是故意搞坏的，还是本来就是菜？都 AI 时代了，菜本身就是坏，一棍子打死没有任何问题。没听说过卸载豆包还要给理由的。 看结果说话。 https://t.co/j

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-04 15:36:35 UTC (post 2128876125996876040)
> people don't even bullpost anymore they just look at you like this https://t.co/b5hcO9osfo

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| BULLPOST | bullpost | +0%, no liq @2.0m | +9%, no liq @5.9m | -1%, no liq @16.9m | -1%, no liq @61.0m | – | no |
| BULLPOST | bullpost | +0%, no liq @2.0m | +0%, no liq @5.9m | +0%, no liq @16.9m | +0%, no liq @61.0m | – | no |
| BULLPOST | bullpost | missed | missed | missed | missed | – | no |
| BULLPOST | bullpost | +0%, no liq @1.7m | +0%, no liq @5.5m | -4%, no liq @16.5m | -4%, no liq @60.6m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 2 s | BULLPOST | Bullpost | bullpost | price not recorded |  |  |  |  |
| 3 s | BULLPOST | Bullpost | bullpost | price not recorded |  |  |  |  |
| 19 s | BULLPOST | BULLPOST | bullpost | price not recorded |  |  |  |  |
| 25 s | BULLPOST | bullpost | bullpost | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-04 16:22:04 UTC (post 2128887572088680501)
> I’ve never felt more comfortable in crypto than I am now, knowing what I hold and who I hold it with

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-04 18:01:43 UTC (post 2128912647076856158)
> We're DOUBLING Callout Rewards for the next 8 days. $1,000,000 per day goes to callers on Pumpfun. Place a trade, post a callout &amp; get r

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| jewdog | hanukkah | missed | missed | missed | missed | – | no |
| jewdog | hanukkah | missed | missed | missed | missed | – | no |
| jewdog | hanukkah | missed | missed | missed | missed | – | no |
| CALLOUT | callout | +0%, no liq @1.0m | +87%, no liq @5.5m | -3%, no liq @15.5m | -3%, no liq @61.1m | – | no |
| CALLOUT | callout, rewards | +0%, no liq @2.1m | +0%, no liq @5.4m | +0%, no liq @15.5m | +0%, no liq @61.1m | – | no |
| CAT | callout | +0%, no liq @2.1m | +0%, no liq @5.4m | +0%, no liq @15.5m | +0%, no liq @61.1m | – | no |
| jewdog | hanukkah | missed | missed | missed | missed | – | no |
| jewdog | hanukkah | missed | missed | missed | missed | – | no |
| jewdog | hanukkah | missed | missed | missed | missed | – | no |
| HANUKKAH | hanukkah | +0%, no liq @2.0m | -12%, no liq @5.3m | -12%, no liq @15.4m | -12%, no liq @61.0m | – | no |
| Hanukkah | hanukkah | +0%, no liq @2.0m | -10%, no liq @5.3m | -10%, no liq @15.4m | -10%, no liq @61.0m | – | no |
| Hanukkah | hanukkah | +0%, no liq @2.0m | +0%, no liq @5.3m | +0%, no liq @15.4m | +0%, no liq @61.0m | – | no |
| HI | hanukkah | +0%, no liq @2.0m | -28%, no liq @5.3m | -39%, no liq @15.4m | -39%, no liq @61.0m | – | no |
| HANUKKAH | hanukkah | +0%, no liq @2.0m | -9%, no liq @5.3m | -18%, no liq @15.3m | -18%, no liq @60.9m | – | no |
| HANUKKAH | hanukkah | missed | missed | missed | missed | – | no |
| HI | hanukkah | missed | missed | missed | missed | – | no |
| CAT | callout | +0%, no liq @1.9m | +0%, no liq @5.2m | -0%, no liq @15.3m | -0%, no liq @60.9m | – | no |
| jewdog | hanukkah | missed | missed | missed | missed | – | no |
| jewdog | hanukkah | missed | missed | missed | missed | – | no |
| jewdog | hanukkah | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 12 s | jewdog | BANGER OG JEW MEME FOR HANUKKAH | hanukkah | price not recorded |  |  |  |  |
| 12 s | jewdog | BANGER OG JEW MEME FOR HANUKKAH | hanukkah | price not recorded |  |  |  |  |
| 12 s | jewdog | BANGER OG JEW MEME FOR HANUKKAH | hanukkah | price not recorded |  |  |  |  |
| 15 s | CALLOUT | Callout | callout | price not recorded |  |  |  |  |
| 16 s | CALLOUT | Callout Rewards | callout, rewards | price not recorded |  |  |  |  |
| 17 s | CAT | Callout and Tail | callout | price not recorded |  |  |  |  |
| 21 s | jewdog | BANGER OG JEW MEME FOR HANUKKAH | hanukkah | price not recorded |  |  |  |  |
| 21 s | jewdog | BANGER OG JEW MEME FOR HANUKKAH | hanukkah | price not recorded |  |  |  |  |
| 21 s | jewdog | BANGER OG JEW MEME FOR HANUKKAH | hanukkah | price not recorded |  |  |  |  |
| 24 s | HANUKKAH | Hanukkah | hanukkah | price not recorded |  |  |  |  |
| 24 s | Hanukkah | Jewish Christmas | hanukkah | price not recorded |  |  |  |  |
| 24 s | Hanukkah | Hanukkah | hanukkah | price not recorded |  |  |  |  |
| 24 s | HI | Hanukkah Inu | hanukkah | price not recorded |  |  |  |  |
| 25 s | HANUKKAH | Happy Hanukkah | hanukkah, happy | price not recorded |  |  |  |  |
| 28 s | HI | Hanukkah Inu | hanukkah | price not recorded |  |  |  |  |
| 28 s | HANUKKAH | Happy Hanukkah | hanukkah, happy | price not recorded |  |  |  |  |
| 30 s | CAT | Callout and Tail | callout | price not recorded |  |  |  |  |
| 34 s | jewdog | BANGER OG JEW MEME FOR HANUKKAH | hanukkah | price not recorded |  |  |  |  |
| 34 s | jewdog | BANGER OG JEW MEME FOR HANUKKAH | hanukkah | price not recorded |  |  |  |  |
| 34 s | jewdog | BANGER OG JEW MEME FOR HANUKKAH | hanukkah | price not recorded |  |  |  |  |
| 40 s | HI | Hanukkah Inu | hanukkah | price not recorded |  |  |  |  |
| 65 s | jewdog | BANGER OG JEW MEME FOR HANUKKAH | hanukkah | price not recorded |  |  |  |  |
| 65 s | jewdog | BANGER OG JEW MEME FOR HANUKKAH | hanukkah | price not recorded |  |  |  |  |
| 65 s | jewdog | BANGER OG JEW MEME FOR HANUKKAH | hanukkah | price not recorded |  |  |  |  |
| 90 s | jewdog | BANGER OG JEW MEME FOR HANUKKAH | hanukkah | price not recorded |  |  |  |  |
| 90 s | jewdog | BANGER OG JEW MEME FOR HANUKKAH | hanukkah | price not recorded |  |  |  |  |
| 90 s | jewdog | BANGER OG JEW MEME FOR HANUKKAH | hanukkah | price not recorded |  |  |  |  |
| 90 s | CALLOUT | CALLOUT | callout | price not recorded |  |  |  |  |
| 92 s | HANUKKAH | Hanukkah | hanukkah | price not recorded |  |  |  |  |
| 92 s | CALLOUT | CALLOUT REWARDS | callout, rewards | price not recorded |  |  |  |  |
| 179 s | HI | Hanukkah Inu | hanukkah | price not recorded |  |  |  |  |
| 197 s | HI | Hanukkah Inu | hanukkah | price not recorded |  |  |  |  |
| 250 s | HANUKKAH | HAPPY HANUKKAH! | hanukkah, happy | price not recorded |  |  |  |  |
| 256 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 257 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 257 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 259 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 259 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 259 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 259 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 259 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 259 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 260 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 286 s | Pois | PUMPFUN HARD SHILL POIS | pumpfun | price not recorded |  |  |  |  |
| 286 s | Pois | PUMPFUN HARD SHILL POIS | pumpfun | price not recorded |  |  |  |  |
| 316 s | Pois | PUMPFUN HARD SHILL POIS CHECK | pumpfun | price not recorded |  |  |  |  |
| 316 s | Pois | PUMPFUN HARD SHILL POIS CHECK | pumpfun | price not recorded |  |  |  |  |
| 316 s | Pois | PUMPFUN HARD SHILL POIS CHECK | pumpfun | price not recorded |  |  |  |  |
| 317 s | Pois | PUMPFUN HARD SHILL POIS CHECK | pumpfun | price not recorded |  |  |  |  |
| 317 s | Pois | PUMPFUN HARD SHILL POIS CHECK | pumpfun | price not recorded |  |  |  |  |
| 363 s | BAC | Buy And Callout | callout | price not recorded |  |  |  |  |
| 381 s | GELT | Hanukkah Gelt | hanukkah | +0% | -2% | -2% | -2% | +0% (0 s) |
| 462 s | CALLOUT | Callout Coin | callout | price not recorded |  |  |  |  |
| 491 s | GELT | Hanukkah Coin | hanukkah | +1% | +51% | -53% | -64% | +142% (418 s) |
| 501 s | GELT | Hanukkah Coin | hanukkah | price not recorded |  |  |  |  |
| 517 s | CALLOUT | World record most callouts | callout | -12% | -18% | -18% | -18% | +0% (0 s) |
| 536 s | ICG | Infinite Callout Glitch | callout | price not recorded |  |  |  |  |
| 537 s | CAT | Callout and Tail | callout | price not recorded |  |  |  |  |
| 582 s | ICG | Infinite Callout Glitch | callout | price not recorded |  |  |  |  |
| 594 s | HOC | Hanukkah coin | hanukkah | price not recorded |  |  |  |  |

## @a1lon9 2026-12-04 18:02:38 UTC (post 2128912881492058591)
> You don't have to kiss the wall! Callout Rewards are available to EVERYONE, not just Pumpfun partners. And no, partners don’t get a secret “

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| KISS | kiss, wall | +0%, no liq @2.5m | -21%, no liq @5.8m | -26%, no liq @15.9m | -26%, no liq @60.4m | – | no |
| KISS | kiss, wall | +0%, no liq @2.5m | +0%, no liq @5.8m | +0%, no liq @15.8m | +0%, no liq @60.3m | – | no |
| WALL | kiss, wall | +0%, no liq @2.4m | -4%, no liq @5.7m | -4%, no liq @15.7m | -4%, no liq @60.2m | – | no |
| KISS | kiss, wall | +0%, no liq @2.3m | -12%, no liq @5.6m | -12%, no liq @15.7m | -12%, no liq @60.2m | – | no |
| WALL | kiss, wall | +0%, no liq @2.3m | +0%, no liq @5.6m | +0%, no liq @15.7m | +0%, no liq @60.1m | – | no |
| Pill | kiss | +0%, no liq @2.2m | +0%, no liq @5.5m | +0%, no liq @15.6m | +0%, no liq @60.0m | – | no |
| KISS | kiss, wall | +0%, no liq @2.2m | +0%, no liq @5.5m | +0%, no liq @15.6m | +0%, no liq @60.0m | – | no |
| Wall | kiss, wall | +0%, no liq @2.1m | -14%, no liq @5.4m | -14%, no liq @15.5m | -14%, no liq @61.1m | – | no |
| KISS | kiss, wall | +0%, no liq @2.0m | -8%, no liq @5.3m | -8%, no liq @15.4m | -8%, no liq @61.0m | – | no |
| CALLOUT | callout | +0%, no liq @2.0m | -11%, no liq @5.3m | -11%, no liq @15.4m | -11%, no liq @61.0m | – | no |
| CALLOUT | callout, rewards | +0%, no liq @2.0m | -10%, no liq @5.3m | -10%, no liq @15.3m | -10%, no liq @60.9m | – | no |
| Wall | kiss, wall | +0%, no liq @1.8m | +0%, no liq @5.1m | +0%, no liq @15.2m | +0%, no liq @60.8m | – | no |
| Wall | kiss, wall | +0%, no liq @1.5m | -54%, no liq @5.9m | -67%, no liq @16.0m | -68%, no liq @60.5m | – | no |
| Pois | pumpfun | +0%, no liq @1.4m | +0%, no liq @5.9m | +0%, no liq @15.9m | +0%, no liq @60.4m | – | no |
| Pois | pumpfun | +0%, no liq @1.4m | +0%, no liq @5.9m | +0%, no liq @15.9m | +0%, no liq @60.4m | – | no |
| Pois | pumpfun | +0%, no liq @1.4m | +0%, no liq @5.9m | +0%, no liq @15.9m | +0%, no liq @60.4m | – | no |
| Pois | pumpfun | +0%, no liq @1.4m | +0%, no liq @5.8m | +0%, no liq @15.9m | +0%, no liq @60.4m | – | no |
| Pois | pumpfun | +0%, no liq @1.4m | +0%, no liq @5.8m | +0%, no liq @15.9m | +0%, no liq @60.4m | – | no |
| Pois | pumpfun | +0%, no liq @1.4m | +0%, no liq @5.8m | +0%, no liq @15.9m | +0%, no liq @60.4m | – | no |
| Pois | pumpfun | +0%, no liq @1.4m | +0%, no liq @5.8m | +0%, no liq @15.9m | +0%, no liq @60.4m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 5 s | KISS | Kiss The Wall | kiss, wall | price not recorded |  |  |  |  |
| 8 s | KISS | Kiss The Wall | kiss, wall | price not recorded |  |  |  |  |
| 14 s | WALL | Kiss The Wall | kiss, wall | price not recorded |  |  |  |  |
| 16 s | KISS | Kiss The Wall | kiss, wall | price not recorded |  |  |  |  |
| 17 s | WALL | Kiss The Wall | kiss, wall | price not recorded |  |  |  |  |
| 23 s | KISS | Kiss The Wall | kiss, wall | price not recorded |  |  |  |  |
| 23 s | Pill | Kiss The Pill | kiss | price not recorded |  |  |  |  |
| 28 s | Wall | Kiss The Wall | kiss, wall | price not recorded |  |  |  |  |
| 32 s | KISS | Kiss The Wall | kiss, wall | price not recorded |  |  |  |  |
| 35 s | CALLOUT | CALLOUT | callout | price not recorded |  |  |  |  |
| 37 s | CALLOUT | CALLOUT REWARDS | callout, rewards | price not recorded |  |  |  |  |
| 47 s | Wall | Kiss The Wall | kiss, wall | price not recorded |  |  |  |  |
| 131 s | Wall | Kiss The Wall | kiss, wall | price not recorded |  |  |  |  |
| 201 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 202 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 202 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 204 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 204 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 204 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 204 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 204 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 204 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 205 s | Pois | PUMPFUN HARD SHILL POIS HELLO?? | pumpfun | price not recorded |  |  |  |  |
| 212 s | Pill | Kiss The Pill | kiss | price not recorded |  |  |  |  |
| 231 s | Pois | PUMPFUN HARD SHILL POIS | pumpfun | price not recorded |  |  |  |  |
| 231 s | Pois | PUMPFUN HARD SHILL POIS | pumpfun | price not recorded |  |  |  |  |
| 261 s | Pois | PUMPFUN HARD SHILL POIS CHECK | check, pumpfun | price not recorded |  |  |  |  |
| 261 s | Pois | PUMPFUN HARD SHILL POIS CHECK | check, pumpfun | price not recorded |  |  |  |  |
| 261 s | Pois | PUMPFUN HARD SHILL POIS CHECK | check, pumpfun | price not recorded |  |  |  |  |
| 262 s | Pois | PUMPFUN HARD SHILL POIS CHECK | check, pumpfun | price not recorded |  |  |  |  |
| 262 s | Pois | PUMPFUN HARD SHILL POIS CHECK | check, pumpfun | price not recorded |  |  |  |  |
| 308 s | BAC | Buy And Callout | callout | price not recorded |  |  |  |  |
| 330 s | Wall | Kiss The Wall | kiss, wall | price not recorded |  |  |  |  |
| 407 s | CALLOUT | Callout Coin | callout | price not recorded |  |  |  |  |
| 462 s | CALLOUT | World record most callouts | callout | -12% | -18% | -18% | -18% | +0% (0 s) |
| 481 s | ICG | Infinite Callout Glitch | callout | price not recorded |  |  |  |  |
| 482 s | CAT | Callout and Tail | callout | price not recorded |  |  |  |  |
| 527 s | ICG | Infinite Callout Glitch | callout | price not recorded |  |  |  |  |
| 551 s | ICG | Infinite Callout Glitch | callout | price not recorded |  |  |  |  |

## @a1lon9 2026-12-04 18:04:35 UTC (post 2128913368618570128)
> *Hanukkah 😭

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| HI | hanukkah | +0%, no liq @1.6m | -8%, no liq @6.0m | -8%, no liq @16.1m | -8%, no liq @60.6m | – | no |
| HI | hanukkah | +0%, no liq @1.3m | +0%, no liq @5.7m | +1%, no liq @15.8m | +1%, no liq @60.3m | – | no |
| HANUKKAH | hanukkah | +0%, no liq @1.5m | +10%, no liq @6.0m | -4%, no liq @16.0m | -6%, no liq @60.5m | – | no |
| GELT | hanukkah | +0%, no liq @1.6m | -3%, no liq @6.0m | -3%, no liq @16.1m | -3%, no liq @60.6m | – | no |
| GELT | hanukkah | +0%, no liq @2.0m | +63%, no liq @5.3m | -50%, no liq @15.4m | -62%, no liq @60.9m | – | no |
| GELT | hanukkah | +0%, no liq @1.8m | -9%, no liq @5.2m | -12%, no liq @15.2m | -12%, no liq @60.8m | – | no |
| HOC | hanukkah | +0%, no liq @1.4m | -1%, no liq @5.9m | -1%, no liq @15.8m | -1%, no liq @60.3m | – | no |
| Hanukkah | hanukkah | +0%, no liq @1.2m | -0%, no liq @5.7m | -4%, no liq @15.7m | -4%, no liq @60.2m | – | no |
| HANUKKAH | hanukkah | +0%, no liq @1.8m | +0%, no liq @5.1m | -0%, no liq @15.1m | -0%, no liq @60.7m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 7 s | HI | Hanukkah Inu | hanukkah | price not recorded |  |  |  |  |
| 25 s | HI | Hanukkah Inu | hanukkah | price not recorded |  |  |  |  |
| 78 s | HANUKKAH | HAPPY HANUKKAH! | hanukkah | price not recorded |  |  |  |  |
| 209 s | GELT | Hanukkah Gelt | hanukkah | +0% | -2% | -2% | -2% | +0% (0 s) |
| 319 s | GELT | Hanukkah Coin | hanukkah | +1% | +51% | -53% | -64% | +142% (418 s) |
| 329 s | GELT | Hanukkah Coin | hanukkah | price not recorded |  |  |  |  |
| 422 s | HOC | Hanukkah coin | hanukkah | price not recorded |  |  |  |  |
| 430 s | Hanukkah | Hanukkah Sandler | hanukkah | price not recorded |  |  |  |  |
| 534 s | HANUKKAH | HanuCallout | hanukkah | price not recorded |  |  |  |  |

## @saylor 2026-12-04 18:04:40 UTC (post 2128913392484393348)
> Not your keys, not your coins. Dormancy is not proof of loss. On Bitcoin, keys let you exercise your property rights. A post-quantum upgrade

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| WGBC | bitcoin | +0%, no liq @1.2m | +0%, no liq @5.7m | -3%, no liq @15.7m | -3%, no liq @60.2m | – | no |
| DBTC | bitcoin | +0%, no liq @1.3m | -85%, no liq @5.7m | -98%, no liq @15.8m | -98%, no liq @60.3m | – | no |
| QC | quantum | missed | missed | missed | missed | – | no |
| HPD | quantum | missed | missed | missed | missed | – | no |
| QPEPE | quantum | missed | missed | missed | missed | – | no |
| bBTC | bitcoin | +0%, no liq @2.0m | -0%, no liq @5.5m | -0%, no liq @15.4m | -0%, no liq @61.0m | – | no |
| 49K | bitcoin | missed | missed | missed | missed | – | no |
| QECKO | quantum | +0%, no liq @1.4m | +0%, no liq @5.9m | -0%, no liq @15.9m | -1%, no liq @60.4m | – | no |
| WGBC | bitcoin | +0%, no liq @2.1m | +0%, no liq @5.4m | +0%, no liq @15.4m | +0%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 91 s | WGBC | WRAPPED GREEN BITCOIN | bitcoin | price not recorded |  |  |  |  |
| 154 s | DBTC | Dead Bitcoin | bitcoin | -96% | -97% | -100% | -100% | +73% (8 s) |
| 171 s | QC | Quantum Cupsey | quantum | price not recorded |  |  |  |  |
| 198 s | HPD | QUANTUM HPD | quantum | price not recorded |  |  |  |  |
| 323 s | QPEPE | Quantum Pepe | quantum | price not recorded |  |  |  |  |
| 375 s | bBTC | Blue Bitcoin | bitcoin | price not recorded |  |  |  |  |
| 414 s | 49K | 49K Bitcoin | bitcoin | price not recorded |  |  |  |  |
| 414 s | QECKO | Quantum Gecko | quantum | price not recorded |  |  |  |  |
| 510 s | WGBC | WRAPPED GREEN BITCOIN | bitcoin | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-04 18:36:14 UTC (post 2128921335334326381)
> the biggest lesson i learned from the hack was to never compromise on wallet security everything should have been secured in a multi-sig fro

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-04 19:06:33 UTC (post 2128928964500426936)
> A crisis is an opportunity. https://t.co/QA2En1eSGx

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| CRISIS | crisis | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.2m | +0%, no liq @61.0m | – | no |
| opportunity | opportunity | +0%, no liq @1.5m | +0%, no liq @6.0m | -1%, no liq @15.9m | -1%, no liq @60.6m | – | no |
| Opportunity | crisis, opportunity | +0%, no liq @1.3m | +0%, no liq @5.8m | +0%, no liq @15.7m | +0%, no liq @60.5m | – | no |
| opportunity | crisis, opportunity | +0%, no liq @1.9m | +0%, no liq @5.2m | -1%, no liq @15.2m | -1%, no liq @61.0m | – | no |
| 危机就 | crisis, opportunity | +0%, no liq @1.1m | -69%, no liq @5.6m | -69%, no liq @15.6m | -69%, no liq @60.3m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 12 s | CRISIS | Crisiscoin | crisis | price not recorded |  |  |  |  |
| 100 s | opportunity | opportunity coin | opportunity | price not recorded |  |  |  |  |
| 313 s | Opportunity | Crisis is opportunity | crisis, opportunity | price not recorded |  |  |  |  |
| 479 s | opportunity | A crisis is an opportuni | crisis, opportunity | price not recorded |  |  |  |  |
| 523 s | 危机就 | A crisis is an opportunity | crisis, opportunity | price not recorded |  |  |  |  |

## @elonmusk 2026-12-04 19:10:59 UTC (post 2128930081397510319)
> 𝕏 keeps reaching new all-time highs of usage! https://t.co/BiZGoW2HYV

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-04 19:34:16 UTC (post 2128935939485339947)
> Crypto assets with 0 tech, 0 utility, 0 software will survive, thrive and *outperform* the rest through the AGI transition. Why? Because if 

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| YO | tech | missed | missed | missed | missed | – | no |
| YO | tech | missed | missed | missed | missed | – | no |
| YO | tech | missed | missed | missed | missed | – | no |
| YO | tech | missed | missed | missed | missed | – | no |
| YO | tech | missed | missed | missed | missed | – | no |
| YO | tech | +0%, no liq @2.1m | +0%, no liq @5.4m | -1%, no liq @15.5m | -1%, no liq @60.3m | – | no |
| YO | tech | missed | missed | missed | missed | – | no |
| YO | tech | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 251 s | YO | TECH IS WORKING!! XMAS CULT | tech | price not recorded |  |  |  |  |
| 256 s | YO | TECH IS WORKING!! XMAS CULT | tech | price not recorded |  |  |  |  |
| 258 s | YO | TECH IS WORKING!! XMAS CULT | tech | price not recorded |  |  |  |  |
| 262 s | YO | TECH IS WORKING!! XMAS CULT | tech | price not recorded |  |  |  |  |
| 266 s | YO | TECH IS WORKING!! XMAS CULT | tech | price not recorded |  |  |  |  |
| 269 s | YO | TECH IS WORKING!! XMAS CULT | tech | price not recorded |  |  |  |  |
| 273 s | YO | TECH IS WORKING!! XMAS CULT | tech | price not recorded |  |  |  |  |
| 278 s | YO | TECH IS WORKING!! XMAS CULT | tech | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-04 19:53:06 UTC (post 2128940679720292427)
> Moving forward - The entire $ANSEM treasury, as well as its token operational flows, will be fully secured by @BitGo’s multi-sig cold storag

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-04 20:18:14 UTC (post 2128947003908382800)
> Cool https://t.co/QCnpCYDbXV

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 1 s | COOL | Cool | cool | price not recorded |  |  |  |  |
| 3 s | COOL | Cool | cool | price not recorded |  |  |  |  |

## @elonmusk 2026-12-04 20:58:44 UTC (post 2128957196318753191)
> If you want to reach the smartest and most important decision-makers on Earth, advertise or promote your post on 𝕏! https://t.co/BiZGoW2HYV

No matching launch in the next 10 minutes.

## @toly 2026-12-04 20:59:28 UTC (post 2128957382063743344)
> How did uptober turn into fudtember

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 10 s | FUDTEMBER | fudtember | fudtember | price not recorded |  |  |  |  |
| 11 s | fudtember | fudtember | fudtember | price not recorded |  |  |  |  |
| 17 s | fudtember | fudtember | fudtember | price not recorded |  |  |  |  |
| 24 s | FUDTEMBER | Fudtember | fudtember | price not recorded |  |  |  |  |
| 28 s | fudtember | fudtember | fudtember | price not recorded |  |  |  |  |
| 32 s | fudtember | fudtember | fudtember | price not recorded |  |  |  |  |
| 34 s | FUDTEMBER | fudtember | fudtember | +0% | -45% | -45% | -45% | +4% (0 s) |
| 37 s | FUDTEMBER | fudtember | fudtember | price not recorded |  |  |  |  |
| 37 s | FUDTEMBER | Flying Unicorn Dog Tember | fudtember | price not recorded |  |  |  |  |
| 39 s | fudtember | fudtember | fudtember | price not recorded |  |  |  |  |
| 47 s | fudtember | fudtember | fudtember | -53% | -56% | -56% | -56% | +0% (0 s) |

## @elonmusk 2026-12-04 21:03:16 UTC (post 2128958339111641387)
> Good assessment https://t.co/vXRYRggk0U

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 2 s | ASSESSMENT | Good assessment | assessment | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-04 21:09:42 UTC (post 2128959956145860887)
> The block0 fee is now live on all new Pumpfun coins and starts at 1%. We will almost certainly see no impact from this change until we begin

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| block0 | block0 | +0%, no liq @1.6m | -4%, no liq @6.0m | -4%, no liq @16.1m | -4%, no liq @60.6m | – | no |
| BLOCK0 | block0 | +0%, no liq @2.0m | +6%, no liq @5.4m | -3%, no liq @15.4m | -3%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 5 s | block0 | block0 | block0 | price not recorded |  |  |  |  |
| 179 s | BLOCK0 | block0 | block0 | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-04 21:13:29 UTC (post 2128960910001897791)
> Learn more about how the block0 fee will increase over the coming days: https://t.co/Bkr2VZFwgc

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| LEARN | learn | +0%, no liq @1.0m | -0%, no liq @5.5m | -1%, no liq @15.5m | -1%, no liq @60.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 12 s | LEARN | Learn more | learn | price not recorded |  |  |  |  |

## @a1lon9 2026-12-04 21:13:35 UTC (post 2128960934479622400)
> The block0 fee is now live, starting at 1%. To repeat what I said yesterday: this is a data-first rollout. The first rate is set so low that

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| Keep | fully | missed | missed | missed | missed | – | no |
| Keep | fully | missed | missed | missed | missed | – | no |
| Keep | fully | +0%, no liq @1.6m | +0%, no liq @6.1m | +0%, no liq @15.0m | +0%, no liq @60.6m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 438 s | Keep | FULLY IMMUTABLE TEK | fully | price not recorded |  |  |  |  |
| 438 s | Keep | FULLY IMMUTABLE TEK | fully | price not recorded |  |  |  |  |
| 438 s | Keep | FULLY IMMUTABLE TEK | fully | price not recorded |  |  |  |  |

## @a1lon9 2026-12-04 21:13:36 UTC (post 2128960936627089478)
> Learn more: https://t.co/Qhur4yMVhf

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 5 s | LEARN | Learn more | learn | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-04 21:19:41 UTC (post 2128962470668554269)
> nothing ever happens -&gt; everything happens suddenly, all at once https://t.co/gh2PTVBxh4

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 7 s | NEH | nothing ever happens | ever, happens, nothing | price not recorded |  |  |  |  |

## @toly 2026-12-04 22:11:24 UTC (post 2128975482184233395)
> She is a 10 but for complexity classes P = BPQ, but the turning machine tape drive has to move faster than the speed of light

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 3 s | BPQ | BPQ | bpq | price not recorded |  |  |  |  |
| 518 s | SPEED | Emperor Darren Watkins JR | speed | price not recorded |  |  |  |  |
| 545 s | SPEED | Emperor Darren Watkins JR | speed | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-04 22:23:59 UTC (post 2128978651492589625)
> so when does the ai supergod start doing cool shit like curing cancer instead of breaking the entirety of the internet

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 4 s | supergod | ai supergod | supergod | price not recorded |  |  |  |  |
| 4 s | SUPERGOD | ai supergod | supergod | price not recorded |  |  |  |  |
| 11 s | HOLYSHIT | holy shit | shit | price not recorded |  |  |  |  |
| 417 s | CNN | BREAKING | breaking | price not recorded |  |  |  |  |
| 517 s | CNN | BREAKING | breaking | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-04 22:24:17 UTC (post 2128978724687401251)
> is that just the following chapter in the saga or

No matching launch in the next 10 minutes.

## @toly 2026-12-04 23:33:39 UTC (post 2128996182840250535)
> 👑👑👑 https://t.co/AUPfZ2hJLf

No matching launch in the next 10 minutes.

## @toly 2026-12-05 00:01:13 UTC (post 2129003118570738089)
> If ECC actually ends up weaker than expected, you can still use your seed phrase to prove you uniquely own the ed25519 address. https://t.co

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| POKOS | seed | +0%, no liq @1.9m | +0%, no liq @5.3m | +0%, no liq @15.2m | +0%, no liq @60.5m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 11 s | POKOS | Proof Of Knowledge Of Seed | seed | -33% | -34% | -34% | -34% | +41% (0 s) |

## @elonmusk 2026-12-05 01:40:09 UTC (post 2129028018085810201)
> Grok Build can help assess and improve your security and it costs peanuts https://t.co/Y7xyanGsC7

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| peanuts | peanuts | +0%, no liq @2.5m | +0%, no liq @5.8m | +0%, no liq @15.7m | +0%, no liq @60.9m | – | no |
| PQG | grok | +0%, no liq @2.4m | +0%, no liq @5.8m | +0%, no liq @15.7m | +0%, no liq @60.8m | – | no |
| QROK | grok | +0%, no liq @2.4m | +0%, no liq @5.8m | -15%, no liq @15.7m | -15%, no liq @60.8m | – | no |
| QROK | grok | +0%, no liq @2.3m | +0%, no liq @5.7m | +0%, no liq @15.6m | +0%, no liq @60.7m | – | no |
| GROKBUILD | build, grok | missed | missed | missed | missed | – | no |
| GROKBULD | grok | +0%, no liq @1.0m | -6%, no liq @5.4m | -6%, no liq @15.3m | -6%, no liq @60.5m | – | no |
| Grok set | grok | +0%, no liq @1.8m | +0%, no liq @5.1m | +0%, no liq @15.0m | +0%, no liq @60.2m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 7 s | peanuts | peanuts | peanuts | price not recorded |  |  |  |  |
| 11 s | PQG | Post Quantum Grok | grok | price not recorded |  |  |  |  |
| 12 s | QROK | Quantum Grok | grok | price not recorded |  |  |  |  |
| 17 s | QROK | Quantum Grok | grok | price not recorded |  |  |  |  |
| 29 s | GROKBUILD | Grok Build | build, grok | price not recorded |  |  |  |  |
| 229 s | GROKBULD | Grok Buld | grok | price not recorded |  |  |  |  |
| 447 s | Grok set | Grok set | grok | price not recorded |  |  |  |  |

## @elonmusk 2026-12-05 03:26:55 UTC (post 2129054886444621999)
> Testing Starship deorbit burn https://t.co/kKKfwhRXDs

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| STARSHIP | burn, deorbit, starship, testing | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.1m | +0%, no liq @60.1m | – | no |
| BURN | burn, deorbit, starship, testing | +0%, no liq @1.9m | +0%, no liq @5.2m | -10%, no liq @15.1m | -10%, no liq @60.1m | – | no |
| STARSHIP | starship | +0%, no liq @1.8m | +0%, no liq @5.1m | -11%, no liq @15.0m | -11%, no liq @60.1m | – | no |
| BURN | burn, deorbit | +0%, no liq @1.0m | +0%, no liq @5.4m | +0%, no liq @15.3m | +0%, no liq @60.4m | – | no |
| BURN | burn, deorbit | +0%, no liq @2.0m | -4%, no liq @5.3m | -4%, no liq @15.2m | -4%, no liq @60.2m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 4 s | BURN | Testing Starship deorbit burn | burn, deorbit, starship, testing | price not recorded |  |  |  |  |
| 4 s | STARSHIP | Testing Starship deorbit burn | burn, deorbit, starship, testing | price not recorded |  |  |  |  |
| 6 s | STARSHIP | Starship | starship | price not recorded |  |  |  |  |
| 252 s | BURN | deorbit | burn, deorbit | price not recorded |  |  |  |  |
| 261 s | BURN | Deorbit Burn | burn, deorbit | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-05 03:28:03 UTC (post 2129055170843885774)
> As the world's first cryptocurrency team to put quantum-resistant signatures on a testnet, TRON attaches great importance to the post-quantu

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| QQ | quantum | +0%, no liq @2.0m | +0%, no liq @5.3m | +0%, no liq @15.2m | +0%, no liq @60.2m | – | no |
| PQSB | quantum | +0%, liq $8,937 @1.9m | +6%, liq $9,217 @5.2m | +150%, liq $15,252 @15.1m | +163%, liq $15,699 @60.1m | $28,774 | no |
| QR | quantum | +0%, no liq @1.4m | -27%, no liq @5.7m | -29%, no liq @15.7m | -29%, no liq @60.7m | – | no |
| LIFE | quantum | +0%, no liq @1.1m | -14%, no liq @5.5m | -14%, no liq @15.4m | -14%, no liq @60.5m | – | no |
| LIFE | quantum | +0%, no liq @1.1m | -18%, no liq @5.4m | -18%, no liq @15.4m | -18%, no liq @60.4m | – | no |
| QBTC | quantum, resistant | +0%, liq $30,813 @1.8m | -99%, liq $2,309 @5.0m | -99%, liq $1,429 @16.1m | -99%, liq $1,453 @61.1m | $36,366 | no |
| Carcal | quantum | +0%, no liq @1.2m | -55%, no liq @5.7m | -73%, no liq @15.6m | -74%, no liq @60.6m | – | no |
| Qarakal | quantum | +0%, no liq @2.0m | +173%, no liq @5.3m | -26%, no liq @15.2m | -54%, no liq @60.2m | – | no |
| PQC | post, quantum | +0%, no liq @1.8m | +0%, no liq @5.1m | +0%, no liq @15.0m | +0%, no liq @60.0m | – | no |
| Qarkal | quantum | +0%, no liq @1.8m | -56%, no liq @5.1m | -62%, no liq @16.1m | -63%, no liq @61.1m | – | no |
| Caracal | quantum | +0%, no liq @1.7m | -14%, no liq @6.1m | -31%, no liq @16.0m | -50%, no liq @61.0m | – | no |
| Carcal | quantum | +0%, no liq @1.4m | -18%, no liq @5.8m | -18%, no liq @15.8m | -19%, no liq @60.8m | – | no |
| Carcal | quantum | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.1m | +0%, no liq @60.1m | – | no |
| Qarakal | quantum | +0%, no liq @1.8m | -1%, no liq @5.1m | -13%, no liq @15.0m | -13%, no liq @60.0m | – | no |
| PQR | post, quantum | +0%, no liq @1.7m | -2%, no liq @5.0m | -5%, no liq @16.1m | -7%, no liq @61.0m | – | no |
| PQR | post, quantum | missed | missed | missed | missed | – | no |
| Caracal | quantum | +0%, no liq @1.3m | +0%, no liq @5.7m | +0%, no liq @15.7m | +0%, no liq @60.6m | – | no |
| Caracal | quantum | +0%, no liq @1.3m | +0%, no liq @5.7m | -1%, no liq @15.7m | -1%, no liq @60.6m | – | no |
| PQC | post, quantum | +0%, no liq @1.1m | -7%, no liq @5.5m | -7%, no liq @15.5m | -7%, no liq @60.5m | – | no |
| Caracal | quantum | +0%, no liq @1.8m | +0%, no liq @5.1m | -2%, no liq @15.0m | -2%, no liq @60.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 60 s | QQ | Quantum Quagmire | quantum | price not recorded |  |  |  |  |
| 65 s | PQSB | Practical Quantum Safe Bitcoin | quantum | price not recorded |  |  |  |  |
| 100 s | QR | QUANTUM RETARDED | quantum | price not recorded |  |  |  |  |
| 112 s | LIFE | Life Before Quantum | quantum | price not recorded |  |  |  |  |
| 117 s | LIFE | Life Before Quantum | quantum | price not recorded |  |  |  |  |
| 141 s | QBTC | Quantum Resistant Bitcoin | quantum, resistant | price not recorded |  |  |  |  |
| 171 s | Carcal | The Quantum Cat | quantum | price not recorded |  |  |  |  |
| 193 s | Qarakal | The Quantum Cat | quantum | price not recorded |  |  |  |  |
| 205 s | PQC | Post Quantum Carcal | post, quantum | price not recorded |  |  |  |  |
| 206 s | Qarkal | The Quantum Cat | quantum | price not recorded |  |  |  |  |
| 211 s | Caracal | The Quantum Cat | quantum | price not recorded |  |  |  |  |
| 226 s | Carcal | The Quantum Cat | quantum | price not recorded |  |  |  |  |
| 266 s | Carcal | The Quantum Cat | quantum | -18% | +54% | +54% | +54% | +196% (68 s) |
| 270 s | Qarakal | The Quantum Cat | quantum | price not recorded |  |  |  |  |
| 274 s | PQR | Post Quantum Rat | post, quantum | price not recorded |  |  |  |  |
| 278 s | PQR | Post Quantum Rat | post, quantum | price not recorded |  |  |  |  |
| 297 s | Caracal | The Quantum Cat | quantum | price not recorded |  |  |  |  |
| 298 s | Caracal | The Quantum Cat | quantum | price not recorded |  |  |  |  |
| 309 s | PQC | Post Quantum Caracal | post, quantum | price not recorded |  |  |  |  |
| 336 s | Caracal | The Quantum Cat | quantum | price not recorded |  |  |  |  |
| 347 s | Qaracal | The Quantum Cat | quantum | price not recorded |  |  |  |  |
| 364 s | Caracal | The Quantum Cat | quantum | price not recorded |  |  |  |  |
| 368 s | Qarakal | The Quantum Cat | quantum | price not recorded |  |  |  |  |
| 397 s | UPGRADE | Upgrade Your Cryptography | cryptography, upgrade | price not recorded |  |  |  |  |
| 426 s | Caracal | The Quantum Cat | quantum | price not recorded |  |  |  |  |
| 465 s | QRA | Quantum Resistant Asset | quantum, resistant | price not recorded |  |  |  |  |
| 474 s | QBTC | Quantum Resistant Bitcoin | quantum, resistant | price not recorded |  |  |  |  |
| 484 s | Caracal | The Quantum Cat | quantum | price not recorded |  |  |  |  |
| 535 s | Qarakal | The Quantum Cat | quantum | price not recorded |  |  |  |  |
| 562 s | Caracal | The Quantum Cat | quantum | price not recorded |  |  |  |  |

## @cz_binance 2026-12-05 03:38:07 UTC (post 2129057705004531804)
> 💯 bitcoin will stay. At the next ATH, people will say, oh that guy is so lucky to have gotten into crypto early. Well, it's not just that th

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| Cz | bitcoin | +0%, no liq @1.5m | +0%, no liq @6.0m | +0%, no liq @15.9m | +0%, no liq @60.9m | – | no |
| PQSB | bitcoin | +0%, no liq @1.6m | -7%, no liq @6.0m | -7%, no liq @15.8m | -7%, no liq @60.9m | – | no |
| GREENBC | bitcoin | +0%, no liq @1.6m | -99%, no liq @6.0m | -99%, no liq @15.9m | -99%, no liq @60.9m | – | no |
| WGBC | bitcoin | +0%, no liq @1.4m | -81%, no liq @5.8m | -82%, no liq @15.7m | -82%, no liq @60.7m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 77 s | Cz | Cz the bitcoin bull | bitcoin | price not recorded |  |  |  |  |
| 143 s | PQSB | Practical Quantum Safe Bitcoin | bitcoin | price not recorded |  |  |  |  |
| 468 s | GREENBC | GREEN BITCOIN | bitcoin | +34% | -99% | -100% | -100% | +420% (34 s) |
| 549 s | WGBC | WRAPPED GREEN BITCOIN | bitcoin | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-05 05:08:33 UTC (post 2129080464434753827)
> $ZEC and $HYPE are two of the assets i'm most interested in heading into 2027 for $ZEC, the $650-$750 weekly support zone is key, and losing

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-05 10:08:05 UTC (post 2129155841433698608)
> TRON is building a new world with small step! https://t.co/p9tPivI8fk

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-05 10:59:53 UTC (post 2129168879343837570)
> November on TRON. 🔻 https://t.co/2AAE8Mhc9g

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-05 12:45:00 UTC (post 2129195331850244515)
> This is a historic opportunity to buy Crypto.

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-05 13:15:00 UTC (post 2129202881912094804)
> Priority is separate. #JustinSunPrize https://t.co/dTZUj4MTET

No matching launch in the next 10 minutes.

## @toly 2026-12-05 14:42:47 UTC (post 2129224973059559489)
> Latest qwen on the gpu is like $4 per proof, and these are the simplest proofs, and it can churn out like 11 in 24 hours on a gh200

No matching launch in the next 10 minutes.

## @toly 2026-12-05 14:43:14 UTC (post 2129225086213439610)
> Lean proofs, is basically how I measure code out put now

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-05 15:00:01 UTC (post 2129229311383314704)
> USDT on TRON, with @Aave and @StaniKulechov. 🔻 https://t.co/LfvDdFr9IA

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-05 15:16:08 UTC (post 2129233365278589371)
> " a computer that doesn't exist yet will kill bitcoin" stupidest narrative of all time Buy

No matching launch in the next 10 minutes.

## @saylor 2026-12-05 15:29:20 UTC (post 2129236686974718114)
> "Déjà FUD" https://t.co/r35vAuA39P

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-05 16:11:55 UTC (post 2129247405401104888)
> 👍 https://t.co/huQKPFShMY

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-05 16:18:10 UTC (post 2129248977014988852)
> Great interview https://t.co/r56Nun9uM5

No matching launch in the next 10 minutes.

## @toly 2026-12-05 17:32:32 UTC (post 2129267691852796382)
> Counter point: gates seems like a huge pos as a person and despite this Windows was $200 while Unix was $2000, neither Sun or Apple or Netsc

No matching launch in the next 10 minutes.

## @toly 2026-12-05 17:41:44 UTC (post 2129270007456768012)
> Clav accidentally publishing a 4d Poincaré conjecture proof was not in my bingo card.

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-05 17:51:53 UTC (post 2129272563310239873)
> Next year will be even bigger https://t.co/LiEx4ndt4d

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-05 17:53:30 UTC (post 2129272967414853664)
> New chart tools for perps on Pumpfun - Hold the chart, drag to your price to set a scale in or trailing stop order - Turn on Popular levels 

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-05 17:53:32 UTC (post 2129272979435770352)
> https://t.co/DeZLiem8WX

No matching launch in the next 10 minutes.

## @toly 2026-12-05 18:12:43 UTC (post 2129277806643483127)
> The end of ivory towers. Everyone is a cryptographer. We need open source models that are trained in the open, otherwise we replace one set 

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-05 18:23:07 UTC (post 2129280423226380508)
> Did a walkthrough of SpaceX Colossus 1 &amp; 2 last night and then our Duke powerplant &amp; Colossus 2 again this morning. They look amazin

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 355 s | $MORNING | BTC Morning | morning | +1% | +1% | +1% | +1% | +14% (10 s) |

## @MustStopMurad 2026-12-05 18:24:34 UTC (post 2129280786562167142)
> spx6900 is the single best investment you can make in all of Crypto right now. Mark my words, bookmark and revisit this tweet in 3 years.

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-05 18:32:58 UTC (post 2129282899773960357)
> Try 𝕏 Money. It is secure and awesome. https://t.co/iLvQUhSOQU

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-05 19:01:49 UTC (post 2129290161989042477)
> Super Heavy https://t.co/8USpt41pXU

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-05 19:06:10 UTC (post 2129291255980888123)
> 🚀 https://t.co/ozXgnm2IU8

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-05 19:18:03 UTC (post 2129294247010693367)
> AI is leveling the playing field for retail traders access to information is becoming less of an edge. the real differentiator will be how y

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-05 19:29:50 UTC (post 2129297211137892862)
> we are living through accelerando and we get to trade it with 100x leverage

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-05 19:56:44 UTC (post 2129303983185645994)
> true facts https://t.co/rquTnvvNAO

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-05 20:20:42 UTC (post 2129310011897897200)
> The $1,000,000 per day Callout Rewards pot has the most egalitarian distribution we’ve ever had, meaning smaller traders are going to eat mo

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-05 21:28:00 UTC (post 2129326948631323051)
> i don't think most people should trade full-time having a steady source of income is an underrated edge in trading, it gives you the flexibi

No matching launch in the next 10 minutes.

## @toly 2026-12-05 23:04:34 UTC (post 2129351253419549089)
> Based https://t.co/Y1T02naNtU

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-05 23:08:30 UTC (post 2129352240603316638)
> Best Crypto Assets in the Post-AI, Post-Quantum World Join our Spaces Tomorrow Sunday (Dec 6) 2pm EST / 7pm UTC Set your reminder below👇 htt

No matching launch in the next 10 minutes.

## @toly 2026-12-05 23:12:30 UTC (post 2129353247991517279)
> 🚂🚂🚂 https://t.co/YPmM01FWXD

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-06 00:15:00 UTC (post 2129368975733625122)
> understanding market psychology is a massive edge in trading euphoria near market tops typically signals that most buyers are already positi

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-06 00:38:40 UTC (post 2129374933432287665)
> Small traders earned MASSIVE rewards on Day 1 of $1M Callout Rewards! These traders each have less than 50 trader followers, but they called

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-06 01:27:35 UTC (post 2129387241827074356)
> Good summary. I know I discussed option 2 on a podcast before, but I'm not married to it. For the record, All three options are fine with me

No matching launch in the next 10 minutes.

## @toly 2026-12-06 02:20:12 UTC (post 2129400486487089421)
> 👑👑👑 https://t.co/kgUeC5j7V3

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-06 04:30:03 UTC (post 2129433162820506052)
> When there is a problem, there is a solution. https://t.co/3Hq0AnNbXM

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-06 04:35:32 UTC (post 2129434542775975943)
> When whale alerts go nuts... Just repost this👇 https://t.co/HamS5wLeEh

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-06 05:32:49 UTC (post 2129448956698698089)
> 👇 https://t.co/6fshB8VHKf

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-06 06:53:46 UTC (post 2129469330492727695)
> True https://t.co/bjRVhRqQbY

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-06 07:21:42 UTC (post 2129476360980898209)
> Lets use AI to find better encryption algos. https://t.co/C6FsbzW1SO

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-06 11:25:21 UTC (post 2129537676886036783)
> what if I told you the 2029 &amp; 2033 crypto cycles will be even crazier than 2017 &amp; 2021?

No matching launch in the next 10 minutes.

## @saylor 2026-12-06 13:24:28 UTC (post 2129567654449225801)
> One dot at a time. https://t.co/yWQZFbRQOu

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-06 14:07:22 UTC (post 2129578447844548983)
> A guide on how to make money: Figure out which Memecoin you think is most likely to still be here, popular in 2033. Buy it, and just chill. 

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-06 14:44:56 UTC (post 2129587901906207178)
> Many new perps traders are joining the Pumpfun app to take advantage of the Callout Rewards boost that runs for the next week. Competition f

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-06 15:11:55 UTC (post 2129594694841819165)
> . @monero 0 fees on @Poloniex https://t.co/0pJZJrYCLm

No matching launch in the next 10 minutes.

## @toly 2026-12-06 16:02:04 UTC (post 2129607314852512053)
> 8kb tx SIMD is already in the works too, and vast majority of txs contain only one signature https://t.co/H9xNFJjQNd

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-06 16:50:47 UTC (post 2129619575419617493)
> The basic reason why we think this is: * Even without any new attacks, bn254 already is down to only ~78 bits of security. This is the whole

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| BN254 | bn254 | +0%, no liq @1.6m | -4%, no liq @5.8m | -4%, no liq @15.2m | -6%, no liq @60.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 384 s | BN254 | BN254 | bn254 | price not recorded |  |  |  |  |

## @VitalikButerin 2026-12-06 16:50:48 UTC (post 2129619578712195422)
> BTW I should explain some of how these whisper networks work. Basically, everyone has a source, potentially multiple sources. Each source do

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| BUY | everyone | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 427 s | BUY | EVERYONE BUY | everyone | price not recorded |  |  |  |  |

## @saylor 2026-12-06 16:56:29 UTC (post 2129621006478119216)
> Bitcoin’s existing cryptography remains secure. No protocol change is needed today. I support developing post-quantum options, but endorse n

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-06 16:58:26 UTC (post 2129621497094500633)
> Pumpfun is one of the fastest growing Hyperliquid builder codes, currently sitting at #3 for 7D volume https://t.co/335DZhzdtD

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| HYPERLIQUI | hyperliquid | +0%, no liq @2.4m | +0%, no liq @5.5m | +0%, no liq @16.0m | +0%, no liq @60.8m | – | no |
| HYPERLIQUID | hyperliquid | +0%, no liq @2.3m | +0%, no liq @5.5m | -10%, no liq @16.0m | -10%, no liq @60.8m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 4 s | HYPERLIQUI | $2.82B routed to Hyperliquid | hyperliquid | price not recorded |  |  |  |  |
| 5 s | HYPERLIQUID | Hyperliquid | hyperliquid | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-06 16:58:28 UTC (post 2129621509123785078)
> https://t.co/fFKJS1EzmH

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-06 17:16:54 UTC (post 2129626148195709338)
> Anyone selling here is selling at THE END of the bear market. Doesn’t make any sense.

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-06 17:38:51 UTC (post 2129631672069128664)
> It took just 9 days to go from $1B in volume to $2B Good milestones while we focus on building the best and most rewarding perps experience 

No matching launch in the next 10 minutes.

## @toly 2026-12-06 17:46:34 UTC (post 2129633613952221279)
> Neon managing local qwen agents is pretty 🔥 https://t.co/6msVV9xr6H

No matching launch in the next 10 minutes.

## @saylor 2026-12-06 18:56:55 UTC (post 2129651315781316977)
> https://t.co/zKcnU1w0sc

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-06 19:01:43 UTC (post 2129652522457637208)
> https://t.co/e8KkHF0yrz

No matching launch in the next 10 minutes.

## @toly 2026-12-06 19:10:56 UTC (post 2129654845120634918)
> Based https://t.co/xlpJdxqSnl

No matching launch in the next 10 minutes.

## @toly 2026-12-06 19:14:31 UTC (post 2129655747311243368)
> Toly loves lean https://t.co/8ZKBrkfw7S

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 6 s | LI | Lean Inu | lean | -55% | -55% | -63% | -63% | +22% (2 s) |
| 8 s | LI | lean inu | lean | +0% | +0% | +0% | +0% | +50% (1 s) |
| 8 s | LEAN | Lean Inu | lean | price not recorded |  |  |  |  |
| 20 s | Toly | The Lean Bull | lean, toly | -45% | -43% | -43% | -43% | +13% (1 s) |
| 371 s | Toly | Toly | toly | -11% | -11% | -1% | -14% | +35% (2 s) |
| 374 s | Toly | Toly loves lean | lean, loves, toly | price not recorded |  |  |  |  |
| 377 s | Toly | The Lean Bull | lean, toly | price not recorded |  |  |  |  |
| 414 s | LI | lean inu | lean | -5% | -5% | -5% | -5% | +31% (0 s) |
| 441 s | Tolean | Toly Loves Lean | lean, loves, toly | -29% | -29% | -39% | -39% | +50% (0 s) |
| 547 s | TLL | Toly loves lean | lean, loves, toly | price not recorded |  |  |  |  |

## @elonmusk 2026-12-06 21:36:06 UTC (post 2129691375545303187)
> Grok Bot can preheat your oven for you while you’re on your way home https://t.co/nvNmIqVrQ1

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 367 s | GOBC | Grok Oven | grok, oven | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-06 21:37:39 UTC (post 2129691765347364993)
> this market drop is irrational. this is a rare buying opportunity.

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-06 21:47:21 UTC (post 2129694207141204297)
> hyperliquid https://t.co/lfhwcWZRHW

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-06 22:04:53 UTC (post 2129698619204792412)
> yessir

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-06 22:11:31 UTC (post 2129700289804685540)
> ahahahahahah

No matching launch in the next 10 minutes.

## @saylor 2026-12-06 22:26:33 UTC (post 2129704073649631249)
> Bitcoin is secure today. The Quantum Transition is about giving holders new ways to protect their bitcoin before they need them. The consens

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-06 22:29:20 UTC (post 2129704773683388520)
> 275X is a big number https://t.co/9AgpxHgDor

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 4 s | NUMBER | 275X is a big number | 275x, number | price not recorded |  |  |  |  |
| 5 s | BIG | Big Number | big, number | price not recorded |  |  |  |  |
| 5 s | 275X | 275X | 275x | price not recorded |  |  |  |  |
| 5 s | 275X | 275X | 275x | price not recorded |  |  |  |  |
| 7 s | 275X | 275X | 275x | price not recorded |  |  |  |  |
| 9 s | 275X | 275X | 275x | price not recorded |  |  |  |  |
| 9 s | 275X | 275X | 275x | price not recorded |  |  |  |  |
| 15 s | 275X | 275X | 275x | -47% | -47% | -47% | -47% | +47% (0 s) |
| 22 s | 275X | 275X Coin | 275x | price not recorded |  |  |  |  |
| 36 s | 275X | This will 275X | 275x | price not recorded |  |  |  |  |
| 38 s | 275X | This will 275X | 275x | price not recorded |  |  |  |  |
| 53 s | 275x | 275x coin | 275x | -15% | -77% | -77% | -77% | +124% (40 s) |
| 74 s | 275X | 275X | 275x | price not recorded |  |  |  |  |
| 91 s | 275x | 275x coin | 275x | price not recorded |  |  |  |  |
| 231 s | 275X | 275X | 275x | price not recorded |  |  |  |  |
| 385 s | 275X | 275X | 275x | price not recorded |  |  |  |  |

## @elonmusk 2026-12-06 22:30:30 UTC (post 2129705065392832542)
> Vindication https://t.co/qOul0Qebov

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 3 s | VINDICATIO | Vindication | vindication | price not recorded |  |  |  |  |
| 4 s | VINDICATION | Vindication | vindication | price not recorded |  |  |  |  |
| 5 s | VINDICATION | Vindication | vindication | price not recorded |  |  |  |  |
| 7 s | vindicated | vindication | vindication | price not recorded |  |  |  |  |
| 33 s | VINDICATIO | Vindication | vindication | price not recorded |  |  |  |  |
| 81 s | vindi | vindication | vindication | price not recorded |  |  |  |  |
| 221 s | VIND | Vindication | vindication | price not recorded |  |  |  |  |

## @elonmusk 2026-12-06 22:36:49 UTC (post 2129706654359036267)
> Be sure to claim your child’s account! Hoping to be able to distribute the first SpaceX shares within a week or so. Then another SpaceX shar

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 5 s | SPCX | 1 Share of SpaceX | share, spacex | price not recorded |  |  |  |  |
| 6 s | SPCX | 1 Share of SpaceX | share, spacex | price not recorded |  |  |  |  |
| 6 s | SPCX | 1 Share of SpaceX | share, spacex | price not recorded |  |  |  |  |
| 8 s | SPACEX | 1 Share of SpaceX | share, spacex | price not recorded |  |  |  |  |
| 10 s | SPACEX | 1 Share of SpaceX | share, spacex | price not recorded |  |  |  |  |
| 12 s | Share | 1 share can change your life | share | price not recorded |  |  |  |  |
| 24 s | 1 | 1 share can change your life | share | price not recorded |  |  |  |  |
| 28 s | SHARE | 1 Share of SpaceX | share, spacex | price not recorded |  |  |  |  |
| 45 s | 1 | Just buy 1 share of spacex | share, spacex | price not recorded |  |  |  |  |
| 58 s | SEAL | SpaceX Corp Seal | spacex | price not recorded |  |  |  |  |
| 98 s | SA | SpaceX Accounts | spacex | price not recorded |  |  |  |  |
| 101 s | SA | SpaceX Accounts | spacex | price not recorded |  |  |  |  |
| 108 s | ONE | One Share And A Dream | share | price not recorded |  |  |  |  |
| 122 s | SXA | SpaceX Accounts | spacex | price not recorded |  |  |  |  |
| 139 s | SA | SpaceX Accounts | spacex | price not recorded |  |  |  |  |
| 145 s | CA | Child Account | account, child | price not recorded |  |  |  |  |
| 155 s | 1 | 1 share and a dream | share | price not recorded |  |  |  |  |
| 187 s | share | 1 share and a dream | share | price not recorded |  |  |  |  |
| 223 s | 2 | 2 shares and a dream | shares | price not recorded |  |  |  |  |
| 223 s | 1 | Just buy 1 share of spacex | share, spacex | price not recorded |  |  |  |  |
| 265 s | Shares | SpaceX Shares and a Dream | shares, spacex | price not recorded |  |  |  |  |
| 267 s | 1Share | 1 share of SpaceX | share, spacex | price not recorded |  |  |  |  |
| 272 s | 1 | 1 share and a dream | share | price not recorded |  |  |  |  |
| 282 s | 2 | 2 shares and a dream | shares | price not recorded |  |  |  |  |
| 285 s | USI | Universal SpaceX Income | spacex | price not recorded |  |  |  |  |
| 306 s | SPACEX | SpaceX Shares and a Dream | shares, spacex | price not recorded |  |  |  |  |
| 466 s | SpaceX | SpaceX | spacex | price not recorded |  |  |  |  |
| 467 s | 1 | 1 Share Of SpaceX | share, spacex | price not recorded |  |  |  |  |
| 477 s | SpaceX | SpaceX | spacex | price not recorded |  |  |  |  |

## @a1lon9 2026-12-06 22:39:50 UTC (post 2129707416010756305)
> Another $1,000,000 has just been paid out in Callout Rewards. Today, over 2,100 people who each have less than 250 trader followers averaged

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| CALLOUT | callout | +0%, no liq @1.1m | +9%, no liq @5.6m | -1%, no liq @15.5m | +0%, no liq @60.0m | – | no |
| CALLOUT | callout, rewards | +0%, no liq @1.1m | +0%, no liq @5.6m | +0%, no liq @15.5m | +0%, no liq @60.0m | – | no |
| Callout | callout, rewards | +0%, no liq @2.7m | +0%, no liq @6.1m | +0%, no liq @16.0m | +0%, no liq @60.5m | – | no |
| CALLOUT | callout, rewards | +0%, no liq @1.6m | +0%, no liq @5.0m | +0%, no liq @16.1m | +0%, no liq @60.6m | – | no |
| CAT | callout | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.1m | +0%, no liq @60.8m | – | no |
| GETPAID | paid | +0%, no liq @1.5m | +0%, no liq @5.9m | +0%, no liq @15.8m | +0%, no liq @60.4m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 3 s | CALLOUT | Callout | callout | price not recorded |  |  |  |  |
| 3 s | CALLOUT | Callout Rewards | callout, rewards | price not recorded |  |  |  |  |
| 39 s | Callout | Callout Rewards | callout, rewards | price not recorded |  |  |  |  |
| 103 s | CALLOUT | Callout Rewards | callout, rewards | price not recorded |  |  |  |  |
| 292 s | CAT | Callout and Tail | callout | price not recorded |  |  |  |  |
| 316 s | GETPAID | You guys are getting paid? | paid | price not recorded |  |  |  |  |

## @a1lon9 2026-12-06 22:40:50 UTC (post 2129707667392532731)
> https://t.co/MoDRRCqhUq

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-06 23:03:35 UTC (post 2129713391250055385)
> “Make your followers money is the method” Real. https://t.co/64fBv70NDO

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| MYFM | followers | +0%, no liq @1.7m | +0%, no liq @6.1m | +0%, no liq @16.0m | +0%, no liq @60.6m | – | no |
| FOLLOWERS | followers | +0%, no liq @1.6m | -4%, no liq @6.1m | -4%, no liq @16.0m | -4%, no liq @60.6m | – | no |
| METHOD | method | +0%, no liq @1.6m | +0%, no liq @6.1m | -7%, no liq @16.0m | -7%, no liq @60.6m | – | no |
| MYFM | followers | +0%, no liq @1.4m | -0%, no liq @5.8m | -0%, no liq @15.7m | -8%, no liq @60.3m | – | no |
| MYFM | followers | +0%, no liq @1.1m | -4%, no liq @5.5m | -4%, no liq @15.4m | -4%, no liq @60.0m | – | no |
| MYFM | followers | +0%, no liq @1.2m | -5%, no liq @5.7m | -5%, no liq @15.7m | -5%, no liq @60.2m | – | no |
| Method | method | +0%, no liq @1.9m | +0%, no liq @5.2m | -11%, no liq @15.2m | -11%, no liq @60.8m | – | no |
| Method | method | +0%, no liq @1.5m | +0%, no liq @5.9m | +0%, no liq @16.0m | -6%, no liq @60.5m | – | no |
| followers | followers | +0%, no liq @1.5m | +0%, no liq @5.9m | -10%, no liq @15.9m | -10%, no liq @60.5m | – | no |
| followers | followers | missed | missed | missed | missed | – | no |
| MONEY | method | +0%, no liq @1.2m | -3%, no liq @5.6m | -3%, no liq @15.6m | -3%, no liq @60.1m | – | no |
| Method | followers, method | +0%, no liq @1.5m | -5%, no liq @5.9m | -5%, no liq @15.9m | -5%, no liq @60.4m | – | no |
| Method | followers, method | +0%, no liq @2.1m | +0%, no liq @5.5m | +0%, no liq @15.5m | +0%, no liq @60.0m | – | no |
| sol | method | +0%, no liq @1.0m | -44%, no liq @5.4m | -44%, no liq @15.5m | -44%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 5 s | IRL | IN REAL LIFE COIN | real | price not recorded |  |  |  |  |
| 5 s | MYFM | Make your followers money | followers, money | price not recorded |  |  |  |  |
| 6 s | METHOD | Method | method | price not recorded |  |  |  |  |
| 6 s | FOLLOWERS | Make your followers money | followers, money | price not recorded |  |  |  |  |
| 24 s | MYFM | Make your followers money | followers, money | price not recorded |  |  |  |  |
| 38 s | IRL | In Real Life COIN | real | price not recorded |  |  |  |  |
| 173 s | MYFM | Make Your Followers Money | followers, money | price not recorded |  |  |  |  |
| 217 s | IRL | In Real Life | real | -91% | -91% | -91% | -91% | +3% (49 s) |
| 296 s | MYFM | Make your followers money | followers, money | price not recorded |  |  |  |  |
| 391 s | Method | The Callout Method | method | price not recorded |  |  |  |  |
| 413 s | Method | The Callout Method | method | price not recorded |  |  |  |  |
| 414 s | followers | Call this & feed your followers | followers | price not recorded |  |  |  |  |
| 415 s | followers | Call this & feed your followers | followers | price not recorded |  |  |  |  |
| 434 s | MONEY | The Method | method, money | -34% | -34% | -34% | -34% | +0% (5 s) |
| 483 s | Method | Make your followers money | followers, method, money | price not recorded |  |  |  |  |
| 508 s | Method | Make your followers money | followers, method, money | price not recorded |  |  |  |  |
| 510 s | sol | Method | method | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-06 23:07:38 UTC (post 2129714411199705461)
> wow what a throw

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-06 23:18:52 UTC (post 2129717236286046579)
> Another $1,000,000 paid out in today’s Callout Rewards! Congratulations to the top 5 earners: 🥇 @Cupseyy 🥈 @PoorGoat_ 🥉 @gr3gor14n 🏅 @harryp

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| DELULULEMO | delululemon | +0%, no liq @1.9m | +0%, no liq @5.3m | +0%, no liq @15.4m | +0%, no liq @60.9m | – | no |
| DELULULEMON | delululemon | +0%, no liq @1.9m | +0%, no liq @5.3m | +0%, no liq @15.4m | -0%, no liq @60.9m | – | no |
| Delululemon | delululemon | +0%, no liq @1.8m | -2%, no liq @5.2m | -2%, no liq @15.3m | -4%, no liq @60.7m | – | no |
| GETPAID | paid | +0%, no liq @1.8m | -11%, no liq @5.2m | -11%, no liq @15.2m | -11%, no liq @60.7m | – | no |
| GETPAID | paid | +0%, no liq @1.3m | -99%, liq $6 @5.8m | -99%, liq $4 @15.8m | -99%, liq $4 @60.3m | $11 | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 1 s | DELULULEMON | Delululemon | delululemon | price not recorded |  |  |  |  |
| 1 s | DELULULEMO | delululemon | delululemon | price not recorded |  |  |  |  |
| 76 s | Delululemon | The Pumpfun Foid | delululemon | price not recorded |  |  |  |  |
| 280 s | GETPAID | You guys are getting paid? | paid | price not recorded |  |  |  |  |
| 444 s | GETPAID | You guys are getting paid? | paid | price not recorded |  |  |  |  |

## @elonmusk 2026-12-06 23:24:51 UTC (post 2129718744012218491)
> This is why rental prices for large, coherent GPU clusters with excellent networking are so valuable! The prices we are being offered are ey

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 11 s | GPU | Gato Processing Unit | gpu | price not recorded |  |  |  |  |
| 23 s | GPU | GPUCOIN | gpu | price not recorded |  |  |  |  |

## @toly 2026-12-06 23:53:03 UTC (post 2129725841190109359)
> 👑👑👑 https://t.co/WjV2kbpDer

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-07 00:20:17 UTC (post 2129732693239984165)
> Gates talks nonsense https://t.co/CBEO2uyCng

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| GATES | gates, nonsense, talks | +0%, no liq @2.7m | +0%, no liq @5.0m | +14%, no liq @15.1m | -1%, no liq @60.5m | – | no |
| GATES | gates, nonsense, talks | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 7 s | GATES | Gates talks nonsense | gates, nonsense, talks | price not recorded |  |  |  |  |
| 320 s | GATES | Gates talks nonsense | gates, nonsense, talks | price not recorded |  |  |  |  |

## @toly 2026-12-07 00:24:05 UTC (post 2129733649662943663)
> Based https://t.co/UkUJwwENcL

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-07 04:27:34 UTC (post 2129794925474803879)
> creator coins are probably my biggest non-consensus bet rn i believe the convergence of social media, trading and the creator economy will e

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-07 05:10:22 UTC (post 2129805696602697800)
> Oh and then you tensor the dimensions. And then you replace the inner "multiply by sqrt(NOT)" with a recursive sub-Walsh. Anyway, there's a 

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-07 05:10:23 UTC (post 2129805700419481989)
> Now, the bigger conclusions. These algorithms are made up of building blocks we've known for decades. But they're complicated *combinations*

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-07 05:10:24 UTC (post 2129805704311734305)
> The fact that they're complicated is also exactly where the galacticness comes from. We saw this before with obfuscation. Both with sub-n-lo

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-07 05:10:25 UTC (post 2129805709319815611)
> For elliptic curves, I've been predicting for a while that more complex algos exist to break them faster than existing black box algos - tha

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-07 05:10:26 UTC (post 2129805714311053609)
> My hopeful long-term prediction for cryptography: https://t.co/igoPWQ0jaB

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| ACA | cryptography | +0%, no liq @2.0m | +0%, no liq @5.3m | +1%, no liq @15.2m | +0%, no liq @60.4m | – | no |
| ACA | cryptography | +0%, no liq @1.2m | +220%, no liq @5.6m | -45%, no liq @15.5m | -45%, no liq @60.7m | – | no |
| ACA | cryptography | +0%, no liq @2.1m | -19%, no liq @5.3m | -13%, no liq @15.3m | -22%, no liq @60.4m | – | no |
| AICA | cryptography | +0%, no liq @2.0m | +0%, no liq @5.2m | -1%, no liq @15.2m | -1%, no liq @60.3m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 146 s | ACA | AI cryptography apocalypse | cryptography | -30% | -30% | -29% | -30% | +13% (3 s) |
| 461 s | ACA | AI Cryptography Apocalypse | cryptography | price not recorded |  |  |  |  |
| 475 s | ACA | AI Cryptography Apocalypse | cryptography | price not recorded |  |  |  |  |
| 481 s | AICA | AI Cryptography Apocalypse | cryptography | price not recorded |  |  |  |  |

## @VitalikButerin 2026-12-07 05:12:40 UTC (post 2129806275651539413)
> Part of why I believe that cryptography will survive, and the "AI cryptography apocalypse" will look have smarter and smarter AIs that keep 

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| ACA | apocalypse, cryptography | +0%, no liq @2.0m | +0%, no liq @5.3m | -14%, no liq @15.2m | -14%, no liq @60.4m | – | no |
| ACT:AI | apocalypse, cryptography | +0%, no liq @1.7m | +0%, no liq @6.0m | +0%, no liq @16.0m | +0%, no liq @60.0m | – | no |
| Apocalypse | apocalypse, cryptography | +0%, no liq @1.1m | -10%, no liq @5.5m | -11%, no liq @15.4m | -19%, no liq @60.6m | – | no |
| ACA | apocalypse, cryptography | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.1m | +0%, no liq @60.3m | – | no |
| Apocalypse | apocalypse, cryptography | +0%, no liq @1.6m | -1%, no liq @6.0m | -1%, no liq @15.9m | -3%, no liq @60.0m | – | no |
| ACA | apocalypse, cryptography | +0%, no liq @1.4m | +9%, no liq @5.8m | -13%, no liq @15.7m | -14%, no liq @60.9m | – | no |
| ACT:Ai | apocalypse, cryptography | +0%, no liq @1.4m | +0%, no liq @5.8m | +0%, no liq @15.7m | +0%, no liq @60.9m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 12 s | ACA | AI cryptography apocalypse | apocalypse, cryptography | -30% | -30% | -29% | -30% | +13% (3 s) |
| 327 s | ACA | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 341 s | ACA | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 347 s | AICA | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 477 s | ACA | AI cryptography apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 496 s | ACT:AI | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 532 s | Apocalypse | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 547 s | ACA | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 565 s | Apocalypse | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 576 s | ACA | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 579 s | ACT:Ai | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |

## @VitalikButerin 2026-12-07 05:17:03 UTC (post 2129807379802018193)
> Part of why I believe that cryptography will survive, and the "AI cryptography apocalypse" will not look like smarter and smarter AIs that k

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 64 s | ACA | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 78 s | ACA | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 84 s | AICA | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 214 s | ACA | AI cryptography apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 233 s | ACT:AI | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 269 s | Apocalypse | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 284 s | ACA | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 302 s | Apocalypse | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 313 s | ACA | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 316 s | ACT:Ai | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 366 s | Apocalypse | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |
| 380 s | ACA | AI Cryptography Apocalypse | apocalypse, cryptography | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-07 05:19:22 UTC (post 2129807961631695056)
> fastest horse in 2027

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| HORSE | horse | +0%, no liq @1.0m | -26%, no liq @5.4m | -26%, no liq @15.3m | -26%, no liq @60.5m | – | no |
| HORSE | horse | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.1m | +0%, no liq @60.3m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 2 s | HORSE | horsecoin | horse | -21% | -26% | -26% | -26% | +0% (0 s) |
| 15 s | HORSE | Horsecoin | horse | price not recorded |  |  |  |  |

## @VitalikButerin 2026-12-07 06:36:22 UTC (post 2129827340578640150)
> Aztec has a layer of protection against BN254 risk because (if you use the right bridges) it does a 2-of-2 between cryptography and TEEs. I 

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-07 07:48:10 UTC (post 2129845408369369217)
> 火币听劝，持续更新 https://t.co/OyJmdVxb02

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-07 11:11:05 UTC (post 2129896474825691536)
> Most of Crypto is still in the TECH + TRADING mindset. I am the MEME + HODL mindset. Soon everyone will understand why.

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| MEME+HODL | hodl, meme | missed | missed | missed | missed | – | no |
| MODL | hodl, meme | missed | missed | missed | missed | – | no |
| Hodl | hodl | missed | missed | missed | missed | – | no |
| Hodl | hodl | missed | missed | missed | missed | – | no |
| MODL | hodl, meme | missed | missed | missed | missed | – | no |
| MODL | hodl, meme | missed | missed | missed | missed | – | no |
| BUY | everyone | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 2 s | MEME+HODL | MEME + HODL | hodl, meme | price not recorded |  |  |  |  |
| 6 s | MODL | MEME + HODL | hodl, meme | price not recorded |  |  |  |  |
| 47 s | Hodl | Hodl | hodl | price not recorded |  |  |  |  |
| 50 s | Hodl | Hodl | hodl | price not recorded |  |  |  |  |
| 124 s | MODL | MEME + HODL | hodl, meme | price not recorded |  |  |  |  |
| 129 s | MODL | MEME + HODL | hodl, meme | price not recorded |  |  |  |  |
| 407 s | BUY | EVERYONE BUY | everyone | price not recorded |  |  |  |  |

## @saylor 2026-12-07 13:02:57 UTC (post 2129924626583023969)
> Strategy has acquired 500 $BTC and repurchased $293M of $STRC. As of 12/6/26, we hold 853,000 BTC and $4.5B of USD Assets. $MSTR https://t.c

No matching launch in the next 10 minutes.

## @saylor 2026-12-07 13:02:58 UTC (post 2129924628768587889)
> Our trades increased Net Reserve by $330M and Net BPS by 289 sats/share before preferred dividends, measured at our average BTC purchase pri

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-07 13:03:44 UTC (post 2129924824588026153)
> TRON Academy with @ucblockchain and @JustinSunPrize. https://t.co/6rrxvDOIfa

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-07 13:41:03 UTC (post 2129934214447742977)
> Crypto has forgotten how to dream. SPX6900 is bringing that back. $69 Trillion and not a cent less.

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| dream | dream | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 52 s | dream | time to dream again | dream | price not recorded |  |  |  |  |

## @cz_binance 2026-12-07 15:30:44 UTC (post 2129961815492919403)
> Block by block... https://t.co/XzgQ3edMHR

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-07 15:45:00 UTC (post 2129965406362497033)
> A notice is not an award. #JustinSunPrize https://t.co/auFuyjdrRb

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-07 16:12:08 UTC (post 2129972233745445201)
> Crypto will bottom before Stocks. Memecoins will bottom before Crypto. Top-tier Memecoins will bottom before Memecoins.

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-07 17:27:31 UTC (post 2129991207699038610)
> Accumulated (bought) more bitcoins over the last month or so. DCA'ed on a (near) daily basis (when my script/agent was running, when I wasn'

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-07 17:54:39 UTC (post 2129998034373140877)
> Very impressed with the activity on Starknet over the past few days. Callers of Starknet tokens on the Pumpfun app earned over $80,000 in Ca

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| SCAT | starknet | missed | missed | missed | missed | – | no |
| SCAT | starknet | missed | missed | missed | missed | – | no |
| STARKFUN | starknet | +0%, no liq @1.6m | +0%, no liq @5.3m | +0%, no liq @16.0m | +0%, no liq @60.7m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 27 s | SCAT | Starknet Cat | starknet | price not recorded |  |  |  |  |
| 69 s | SCAT | Starknet Cat | starknet | price not recorded |  |  |  |  |
| 405 s | STARKFUN | Starknet | starknet | price not recorded |  |  |  |  |

## @cz_binance 2026-12-07 18:04:40 UTC (post 2130000553518440833)
> From 4 days ago. https://t.co/mL3VbQC4V7

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-07 18:11:27 UTC (post 2130002262634434794)
> Interesting https://t.co/OvwANp8jIT

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-07 18:12:59 UTC (post 2130002646883049713)
> Yes https://t.co/iJcGyUiXJf

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-07 18:56:32 UTC (post 2130013607182340564)
> SPX6900 isn't just the "final evolution" of Memecoins. SPX6900 is the "final evolution" of Crypto. Sounds “delusional” today, but will be de

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| SPX6900 | spx6900 | missed | missed | missed | missed | – | no |
| SPX6900 | evolution, final, spx6900 | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 49 s | SPX6900 | SPX6900 | spx6900 | price not recorded |  |  |  |  |
| 220 s | SPX6900 | final evolution | evolution, final, spx6900 | price not recorded |  |  |  |  |

## @elonmusk 2026-12-07 19:11:35 UTC (post 2130017394873840005)
> Robotaxi Miami https://t.co/qmvSr4KEAx

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 6 s | ROBOTAXI | Robotaxi Miami | miami, robotaxi | price not recorded |  |  |  |  |
| 339 s | ROTX | Robotaxi Miami | miami, robotaxi | price not recorded |  |  |  |  |
| 524 s | ROTX | Robotaxi Miami | miami, robotaxi | price not recorded |  |  |  |  |

## @elonmusk 2026-12-07 19:42:30 UTC (post 2130025175446159395)
> We’re so BACK!! 🤣🤣 https://t.co/XlmLR5tmVH

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-07 19:44:16 UTC (post 2130025618704421222)
> The ECHR system has been abused to a catastrophic level. All countries should leave it. https://t.co/AI57Y3olOI

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 28 s | ECHR | ECHR | echr | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-07 21:11:16 UTC (post 2130047515605295315)
> so they ousted jensen for being publicly supportive of open source models while fearmongering the death of every cybersecurity system on the

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-07 21:48:56 UTC (post 2130056994438721925)
> machine god flow https://t.co/gw3m5ZBmnQ

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-07 21:50:12 UTC (post 2130057310718583154)
> yep https://t.co/x4K0KC0Iik

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-07 22:23:41 UTC (post 2130065740606935448)
> More NEW perps features on the Pumpfun app! - Scale into a price range with up to 20 limit orders - Drag your take profit and watch the PNL 

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| PUMPFUN | perps, pumpfun | +0%, no liq @1.3m | +0%, no liq @5.9m | +0%, no liq @15.0m | -7%, no liq @60.1m | – | no |
| 👍 | watch | +0%, no liq @2.1m | +0%, no liq @5.4m | +0%, no liq @15.6m | -0%, no liq @60.7m | – | no |
| 👍 | watch | +0%, no liq @1.7m | +0%, no liq @5.0m | +0%, no liq @15.2m | -0%, no liq @60.3m | – | no |
| 👍 | watch | +0%, no liq @1.5m | +0%, no liq @6.0m | +0%, no liq @15.1m | -0%, no liq @60.1m | – | no |
| PUMP.FUN | pumpfun | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 3 s | PUMPFUN | Pumpfun Perps | perps, pumpfun | price not recorded |  |  |  |  |
| 33 s | 👍 | THIS WILL CRIME TO A MIL WATCH | watch | price not recorded |  |  |  |  |
| 57 s | 👍 | THIS WILL CRIME TO A MIL WATCH | watch | price not recorded |  |  |  |  |
| 68 s | 👍 | THIS WILL CRIME TO A MIL WATCH | watch | price not recorded |  |  |  |  |
| 106 s | PUMP.FUN | Pump.fun Newsletter | pumpfun | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-07 22:23:42 UTC (post 2130065745010925834)
> https://t.co/q2aEtaQ7gM

No matching launch in the next 10 minutes.

## @toly 2026-12-07 22:39:49 UTC (post 2130069799883718876)
> 🧠🧠🧠 https://t.co/tRczOctofL

No matching launch in the next 10 minutes.

## @toly 2026-12-07 22:45:24 UTC (post 2130071204459638980)
> It’s actually really challenging to prompt correctly in a way that a human can understand. Find a practical user story: * Alice is long at $

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 14 s | Alice | Be Like Alice | alice | price not recorded |  |  |  |  |
| 16 s | BOB | Be Like Bob | bob | price not recorded |  |  |  |  |
| 38 s | B&A | Be like Bob and Alice | alice | price not recorded |  |  |  |  |
| 41 s | Alice | Be Like Alice | alice | price not recorded |  |  |  |  |
| 42 s | Alice | This is Alice | alice | price not recorded |  |  |  |  |
| 50 s | ALICE | Be Like Alice | alice | price not recorded |  |  |  |  |
| 51 s | Alice | Be like alice | alice | price not recorded |  |  |  |  |

## @toly 2026-12-07 22:49:34 UTC (post 2130072250737103310)
> Imagine a future where you can tell your trading clanker to only take on chain positions that provably have zero smart contract risk.

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-07 22:56:40 UTC (post 2130074040811344192)
> We've been working hard to give you the best possible experience for trading perps on mobile, and that's echoed in the tens of updates we've

No matching launch in the next 10 minutes.

## @toly 2026-12-07 23:20:04 UTC (post 2130079928741921044)
> I think it’s going to end cheaper for banks to go pqai by just using crypto rails than to update legacy systems. https://t.co/uK8zCocMbD

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 5 s | PQAI | Post Quantum Artificial Inu | pqai | price not recorded |  |  |  |  |
| 91 s | PQAI | Post Quantum Artificial Inu | pqai | price not recorded |  |  |  |  |
| 352 s | PQAI | Post Quantum Artificial Inu | pqai | price not recorded |  |  |  |  |

## @toly 2026-12-07 23:23:24 UTC (post 2130080765363011655)
> We’ll have falcon and ml-dsa and sphincs. https://t.co/jVmGkLSs8W

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 13 s | FALCON | The Falcon | falcon | price not recorded |  |  |  |  |
| 72 s | FALCON | The Falcon | falcon | price not recorded |  |  |  |  |
| 302 s | QTAPIR | Falcon Tapir | falcon | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-08 00:07:24 UTC (post 2130091840044958041)
> https://t.co/3nxIDIzaDr

No matching launch in the next 10 minutes.

## @toly 2026-12-08 00:28:04 UTC (post 2130097040369877431)
> 🧠🧠🧠 https://t.co/KXOvxtDOZE

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-08 00:42:33 UTC (post 2130100684318290370)
> Starship launches from Cape Canaveral for the first time next month https://t.co/5vJDsjNMJW

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| STARSHIP | cape, starship | +0%, no liq @1.8m | -2%, no liq @5.2m | -2%, no liq @15.1m | -2%, no liq @61.1m | – | no |
| OG | month | missed | missed | missed | missed | – | no |
| OG | month | missed | missed | missed | missed | – | no |
| OG | month | missed | missed | missed | missed | – | no |
| OG | month | missed | missed | missed | missed | – | no |
| OG | month | missed | missed | missed | missed | – | no |
| OG | month | missed | missed | missed | missed | – | no |
| OG | month | missed | missed | missed | missed | – | no |
| OG | month | missed | missed | missed | missed | – | no |
| OG | month | missed | missed | missed | missed | – | no |
| OG | month | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 131 s | STARSHIP | Starship Cape | cape, starship | price not recorded |  |  |  |  |
| 345 s | OG | 9 MONTH OLD OG | month | price not recorded |  |  |  |  |
| 345 s | OG | 9 MONTH OLD OG | month | price not recorded |  |  |  |  |
| 352 s | OG | 9 MONTH OLD OG | month | price not recorded |  |  |  |  |
| 352 s | OG | 9 MONTH OLD OG | month | price not recorded |  |  |  |  |
| 355 s | OG | 9 MONTH OLD OG | month | price not recorded |  |  |  |  |
| 355 s | OG | 9 MONTH OLD OG | month | price not recorded |  |  |  |  |
| 364 s | OG | 9 MONTH OLD OG | month | price not recorded |  |  |  |  |
| 364 s | OG | 9 MONTH OLD OG | month | price not recorded |  |  |  |  |
| 370 s | OG | 9 MONTH OLD OG | month | price not recorded |  |  |  |  |
| 370 s | OG | 9 MONTH OLD OG | month | price not recorded |  |  |  |  |

## @elonmusk 2026-12-08 00:43:23 UTC (post 2130100895849574465)
> They’re hiding shady activities https://t.co/NptZiN3hBq

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-08 00:43:35 UTC (post 2130100945577230821)
> Exactly https://t.co/FbclJRMxJz

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-08 00:45:31 UTC (post 2130101432791527889)
> just don't die

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| die | die | +0%, no liq @2.0m | -2%, no liq @5.4m | -3%, no liq @15.3m | -3%, no liq @60.2m | – | no |
| die | die | +0%, no liq @2.0m | +0%, no liq @5.3m | +0%, no liq @15.2m | +0%, no liq @60.1m | – | no |
| DIE | die | +0%, no liq @1.9m | -2%, no liq @5.2m | -3%, no liq @15.2m | -9%, no liq @60.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 6 s | die | just don't die | die | price not recorded |  |  |  |  |
| 9 s | die | just don't die | die | price not recorded |  |  |  |  |
| 15 s | DIE | just don't die | die | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-08 02:14:24 UTC (post 2130123801958715544)
> Visual representation of the 191 people who earned over $1000 from Callout Rewards today Just start calling. https://t.co/1QOl2Dgybg

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| CAT | callout | missed | missed | missed | missed | – | no |
| CALLING | calling, start | +0%, no liq @1.4m | -7%, no liq @5.9m | -21%, no liq @15.9m | -21%, no liq @60.3m | – | no |
| PILL | callout | +0%, no liq @1.8m | +0%, no liq @5.2m | -7%, no liq @15.2m | -7%, no liq @60.7m | – | no |
| CALLING | calling, start | +0%, no liq @1.6m | +9%, no liq @5.0m | +0%, no liq @16.1m | +0%, no liq @60.5m | – | no |
| CP | callout | +0%, no liq @1.2m | +0%, no liq @5.7m | +0%, no liq @15.7m | +0%, no liq @60.1m | – | no |
| CALLING | calling, start | +0%, no liq @1.0m | -41%, liq $2,639 @5.5m | -59%, liq $2,035 @15.5m | -60%, liq $1,991 @61.0m | $4,082 | no |
| CALLING | calling, start | +0%, no liq @1.8m | -53%, no liq @5.1m | -64%, no liq @15.1m | -64%, no liq @60.7m | – | no |
| CALLING | calling, start | +0%, no liq @1.8m | -54%, no liq @5.1m | -82%, no liq @15.1m | -88%, no liq @60.6m | – | no |
| JohnCaller | calling | +0%, no liq @1.5m | +0%, no liq @6.0m | +0%, no liq @15.9m | +0%, no liq @60.5m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 63 s | CAT | Callout and Tail | callout | price not recorded |  |  |  |  |
| 136 s | CALLING | JUST START CALLING | calling, start | price not recorded |  |  |  |  |
| 178 s | PILL | Callout Pill | callout | price not recorded |  |  |  |  |
| 190 s | CALLING | JUST START CALLING | calling, start | price not recorded |  |  |  |  |
| 214 s | CP | Callout Pill | callout | price not recorded |  |  |  |  |
| 294 s | CALLING | Just Start Calling | calling, start | price not recorded |  |  |  |  |
| 314 s | CALLING | Just Start Calling | calling, start | price not recorded |  |  |  |  |
| 315 s | CALLING | Just Start Calling | calling, start | price not recorded |  |  |  |  |
| 531 s | JohnCaller | John Pork is calling | calling | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-08 02:25:09 UTC (post 2130126506697318670)
> starknet should be like +30% on this elliptic curve news but nobody knows what it actually is

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| ECC | elliptic | missed | missed | missed | missed | – | no |
| ECC | elliptic | missed | missed | missed | missed | – | no |
| ECC | elliptic | +0%, no liq @1.7m | +0%, no liq @6.1m | +0%, no liq @15.0m | +0%, no liq @60.6m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 24 s | ECC | Elliptic Curved Cock | elliptic | price not recorded |  |  |  |  |
| 27 s | ECC | Elliptic Curved Cock | elliptic | price not recorded |  |  |  |  |
| 76 s | ECC | Elliptic Curved Cock | elliptic | price not recorded |  |  |  |  |

## @VitalikButerin 2026-12-08 04:15:21 UTC (post 2130154239066562998)
> AI summary of yesterday's ACDT in pictures, courtesy of Qwen4:35B running on my laptop. It finished in under a minute. It really is feeling 

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-08 04:32:06 UTC (post 2130158454014939477)
> DEX volume on TRON. 🔻 https://t.co/c2DtxtoxKf

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-08 04:34:31 UTC (post 2130159061694119978)
> My current opinion is also that we should sprint an I* containing just EIP-8288 with leanPCS and maybe one or two other tiny things and get 

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| SI | super | +0%, no liq @2.1m | -1%, no liq @5.5m | -2%, no liq @16.1m | -2%, no liq @60.2m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 285 s | SI | Super Idiocracy | super | -2% | -2% | -3% | -3% | +60% (1 s) |

## @justinsuntron 2026-12-08 04:54:00 UTC (post 2130163965552411092)
> TRON keep building. 🔻 https://t.co/zS3GMPL5K6

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-08 05:13:40 UTC (post 2130168915754156081)
> Liang Jie Cai should have made it home safely; I’m donating in his memory to support his wife, 11-year-old son and 75-year-old mother, who d

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| FSD | fully | +0%, no liq @2.0m | +0%, no liq @5.5m | +0%, no liq @16.1m | +0%, no liq @60.4m | – | no |
| 梁杰财 | liang | +0%, no liq @2.1m | +0%, no liq @5.7m | +0%, no liq @15.0m | +0%, no liq @60.5m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 104 s | FSD | Fully Sentient Driving | fully | price not recorded |  |  |  |  |
| 167 s | 梁杰财 | Justice for Liang Jie Cai | liang | price not recorded |  |  |  |  |

## @cz_binance 2026-12-08 05:17:20 UTC (post 2130169835678281932)
> (Some) Blockchains are going through constant streams of upgrades. https://t.co/aMZVzTf4bh

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-08 05:45:00 UTC (post 2130176798516249051)
> MiniMax M4 on @BAI_AGI, with @MiniMax_AI. https://t.co/FyYKj120ap

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-08 07:26:16 UTC (post 2130202285020192879)
> Donated $20,000 (through my lawyer).

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-08 10:14:37 UTC (post 2130244651206705596)
> Markets used to reward High IQ people Going forward, markets will reward High EQ people.

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-08 11:00:04 UTC (post 2130256090613141798)
> 495 open submissions. #JustinSunPrize https://t.co/EHweoTZpVI

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-08 12:10:07 UTC (post 2130273718513307922)
> Top Tier "Memecoins" will outperform all other crypto categories.

No matching launch in the next 10 minutes.

## @saylor 2026-12-08 14:13:15 UTC (post 2130304706975072369)
> We’re living through the Quantum Panic. The irony is that investors are fleeing Bitcoin, the world’s most secure monetary network, for less 

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| Vault | quantum | +0%, no liq @1.7m | +0%, no liq @5.4m | +0%, no liq @15.4m | +0%, no liq @60.5m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 598 s | Vault | Post Quantum Vault | quantum | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-08 14:40:16 UTC (post 2130311503513547249)
> The Bull Run is coming.

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-08 14:44:31 UTC (post 2130312571580489901)
> Eleven hours a day, Jacky Liang Jie Cai stood at a stove in a Brooklyn kitchen so that the people he loved would never go hungry. After one 

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-08 14:45:04 UTC (post 2130312713792585925)
> https://t.co/cBWSTYpTA9

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-08 14:55:38 UTC (post 2130315371886645494)
> 梁杰才，广东人，四十二岁。 四年前，他离开家乡来到纽约，在布鲁克林一家粤菜馆做厨师，每天工作十一个小时，供养国内的家人。在海外的中国人，很多都是这样走过来的。 十一月下旬的一个夜晚，他下班乘地铁回住处，途中遭人殴打，重伤入院。九天后，他离开了人世。 https://t.co/78

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-08 15:37:35 UTC (post 2130325928735887591)
> 火币全网最强的XMR家园！ https://t.co/FfxGnxFMX4

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-08 17:03:29 UTC (post 2130347544009912619)
> If you do your research, it becomes obvious which crypto assets will be the biggest winners. The only remaining battle is You vs. You Do you

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-08 17:29:53 UTC (post 2130354188093988962)
> We're giving away $1,000,000 to the BEST 30 eligible traders on Pumpfun who achieve the highest spot PnL by Christmas Eve with a starting ba

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-08 17:30:01 UTC (post 2130354224433361246)
> How your $10,000 starting balance works The $10,000 competition balance tracks all of your trades which you opt to count towards the competi

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-08 17:30:02 UTC (post 2130354229214859634)
> Rules Traders are ranked by total spot PnL (realized + unrealized) at the end of the competition. Perps, prediction markets &amp; packs PnL 

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-08 17:30:03 UTC (post 2130354233358921845)
> Competition starts Thursday, December 10 at 16:00 UTC and ends Thursday, December 24 at 16:00 UTC. You can join at any point before it ends.

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-08 17:30:06 UTC (post 2130354244805181476)
> https://t.co/bLMV9me3pS

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-08 17:32:21 UTC (post 2130354808469025017)
> This is one of the hardest stretches the trenches have ever been through, and it's exactly why we’re doing everything we can to keep the eco

No matching launch in the next 10 minutes.

## @toly 2026-12-08 19:03:36 UTC (post 2130377773290254636)
> 👑👑👑 https://t.co/p0UI0fAmUT

No matching launch in the next 10 minutes.

## @toly 2026-12-08 19:05:38 UTC (post 2130378285200847018)
> If there is only one accelerationist left, than I am the last accelerationist https://t.co/rPfEYXPOwY

No matching launch in the next 10 minutes.

## @toly 2026-12-08 19:06:16 UTC (post 2130378443523310071)
> 👑👑👑 https://t.co/ZAlk7JyLCY

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-08 19:37:24 UTC (post 2130386278852198891)
> Register your child to be able to receive SpaceX shares and many other benefits from people like Michael Dell’s generous gift! Our goal is t

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-08 19:40:42 UTC (post 2130387112579182788)
> China really is incredible! We need to step up our game in America in many areas, solar being particularly critical. Tesla and SpaceX are bu

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-08 19:56:30 UTC (post 2130391088187982112)
> What I mean by super intelligence and robotics enabling universal epic income is that everyone can live a better life than any billionaire c

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-08 20:12:49 UTC (post 2130395194805657938)
> SPX6900 will flip the stock market. It will be everywhere, and the world will readjust. https://t.co/I2m8uXONxv

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-08 20:26:54 UTC (post 2130398739177357802)
> Very cool story here that proves anyone can earn Callout Rewards if they're willing to put the work in. We often see claims that "only KOLs 

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-08 20:32:36 UTC (post 2130400171187995064)
> W https://t.co/OQ44YxAPSD

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-08 20:33:40 UTC (post 2130400439526891853)
> anyone can do it if you're willing to put the work in! https://t.co/NzVMjoUu8F

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-08 20:33:50 UTC (post 2130400483151933556)
> definition of making a name for yourself on the Pumpfun app https://t.co/A8yY5LYpFQ

No matching launch in the next 10 minutes.

## @saylor 2026-12-08 20:51:37 UTC (post 2130404956431651159)
> Bitcoiners Are Back https://t.co/AVte6D0Thm

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-08 20:58:34 UTC (post 2130406706601730256)
> anyone else hearing the cloudflare rumors?

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-08 21:48:26 UTC (post 2130419254503834053)
> https://t.co/ngpP8fYqUd

No matching launch in the next 10 minutes.

## @toly 2026-12-08 22:04:09 UTC (post 2130423211108290685)
> PQIBRL https://t.co/VOplCLzS32

No matching launch in the next 10 minutes.

## @toly 2026-12-08 22:59:03 UTC (post 2130437027737018681)
> 👑👑👑 https://t.co/luMamwac2O

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-08 23:34:33 UTC (post 2130445961272992199)
> https://t.co/ifGNYyx0yI https://t.co/jKqOvD2ZL2

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-08 23:52:58 UTC (post 2130450595979080047)
> Neuralink https://t.co/iABZ2wwCIJ

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-09 00:02:50 UTC (post 2130453078025679062)
> jokes aside next year how all of this is handled is going to be very important, hopefully everybody aligns in the best way possible https://

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-09 00:25:27 UTC (post 2130458771709210888)
> there's infinite bangers in here https://t.co/ixQG0Xbtty

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-09 00:36:34 UTC (post 2130461567041114132)
> Their CEO was worried about bitcoin... 🤣 https://t.co/tFcyoJu1zn

No matching launch in the next 10 minutes.

## @toly 2026-12-09 01:04:40 UTC (post 2130468637513535898)
> A higher level language like lean is its own jevons paradox for models. The weaker models, flash-light or qwen, are able to deterministicall

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-09 02:21:50 UTC (post 2130488059296694391)
> https://t.co/NBOFM9P4F6

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-09 03:31:28 UTC (post 2130505584499929204)
> FYI: Akamai, Imperva, AWS CloudFront + AWS WAF, and Fastly are all alternatives to Cloudflare. https://t.co/M3DmANvjPz

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-09 03:41:05 UTC (post 2130508004432973994)
> There seems to be a bit of unhealthy “donation competition” among a few Chinese donors, driven by self publicity reasons. Donations should c

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-09 04:13:11 UTC (post 2130516082637299916)
> Beautiful https://t.co/I4QfwSKo8p

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-09 04:18:48 UTC (post 2130517494641360924)
> True https://t.co/a0t43qD96k

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-09 07:06:41 UTC (post 2130559745094476225)
> 我的团队已经与@RoofKorean7 取得联系，并且正在积极的跟当地组织和志愿者沟通协调。一切已经串起来了，请关注我们最后的行程安排，会尽快发出。 12/12 Jacky Day 谢谢 My team has connected with @RoofKorean7 and is

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-09 07:40:36 UTC (post 2130568280587034661)
> Let's just grab a beer on a rooftop together. Keep it chill. 🍻 https://t.co/EdJp7qUzNI

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| beer | beer | +0%, no liq @1.8m | +0%, no liq @5.9m | +0%, no liq @15.1m | +0%, no liq @60.4m | – | no |
| beer | beer | +0%, no liq @1.0m | +12%, no liq @5.1m | +12%, no liq @15.3m | +12%, no liq @60.6m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 191 s | beer | beer | beer | -79% | -79% | -79% | -79% | +21% (7 s) |
| 302 s | beer | beer | beer | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-09 07:44:09 UTC (post 2130569172660985874)
> https://t.co/Id9VsXTy4C is teaming up with @BAI_AGI! https://t.co/dOYyEc4CU3

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-09 07:47:48 UTC (post 2130570091611996384)
> https://t.co/Id9VsXTy4C is teaming up with @Baidu_Inc ! https://t.co/dOYyEc4CU3

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-09 08:25:47 UTC (post 2130579650699268208)
> Merry Christmas 🎁🎄 https://t.co/mEN1t7aI5H

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 1 s | MERRY | Merry Christmas | christmas, merry | price not recorded |  |  |  |  |
| 5 s | MERRY | Merry Christmas | christmas, merry | price not recorded |  |  |  |  |
| 372 s | CHRISTMAS | Christmas Coin | christmas | -27% | -27% | -33% | -33% | +76% (0 s) |

## @elonmusk 2026-12-09 09:05:23 UTC (post 2130589617208574300)
> Yeah https://t.co/8Gnyk2viir

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 8 s | YEAH | Yeah | yeah | -3% | -3% | -3% | -3% | +7% (0 s) |

## @elonmusk 2026-12-09 09:06:36 UTC (post 2130589922134544720)
> Yes https://t.co/9wZGGeafOw

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-09 10:45:14 UTC (post 2130614745816555618)
> Never use leverage. Only Hold. Only DCA. This is the only way to win in Crypto.

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| OHOD | hold | missed | missed | missed | missed | – | no |
| OHOD | hold | missed | missed | missed | missed | – | no |
| OHOD | hold | +0%, no liq @1.2m | -0%, no liq @5.3m | -0%, no liq @15.9m | -0%, no liq @60.8m | – | no |
| OHOD | hold | +0%, no liq @1.1m | +0%, no liq @5.2m | +0%, no liq @15.8m | +0%, no liq @60.7m | – | no |
| hodlll | hold | +0%, no liq @1.3m | -41%, no liq @5.5m | -41%, no liq @16.0m | -41%, no liq @60.9m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 132 s | OHOD | Only Hold Only DCA | hold | price not recorded |  |  |  |  |
| 134 s | OHOD | Only Hold Only DCA | hold | price not recorded |  |  |  |  |
| 138 s | OHOD | Only Hold Only DCA | hold | price not recorded |  |  |  |  |
| 145 s | OHOD | Only Hold Only DCA | hold | price not recorded |  |  |  |  |
| 255 s | hodlll | we buy and hold? | hold | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-09 10:55:01 UTC (post 2130617207369724132)
> 哪个模型优惠多力度大，一眼就看出来了 https://t.co/GxPrUddz01

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-09 11:06:18 UTC (post 2130620045604848038)
> 又上央视了。团结就是力量。 https://t.co/Tvh8ZoxUSh

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-09 13:06:01 UTC (post 2130650174141673917)
> Community has always been the most important source of value for every Crypto Asset. Because of AI, Community will become a 1,000x more impo

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-09 14:36:46 UTC (post 2130673012446015775)
> 👇 https://t.co/5mLmpcSogg

No matching launch in the next 10 minutes.

## @saylor 2026-12-09 14:48:58 UTC (post 2130676081732788502)
> AI will take your job long before it takes your Bitcoin.

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| BITCAT | bitcoin | +0%, no liq @2.0m | +1%, no liq @5.2m | +1%, no liq @15.8m | +1%, no liq @60.5m | – | no |
| BITCAT | bitcoin | +0%, no liq @1.9m | +33%, no liq @5.1m | -88%, no liq @15.7m | -88%, no liq @60.4m | – | no |
| NEEB | bitcoin | +0%, no liq @1.5m | -3%, no liq @5.7m | -3%, no liq @15.3m | -3%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 82 s | BITCAT | Bitcoin Cat | bitcoin | price not recorded |  |  |  |  |
| 152 s | BITCAT | Bitcoin Cat | bitcoin | price not recorded |  |  |  |  |
| 433 s | NEEB | Not Employed Earning Bitcoin | bitcoin | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-09 15:34:28 UTC (post 2130687531066748988)
> You have no idea how lucky you are to be here in Crypto at this moment. I genuinely hope you are able to see the right asset and Hold it for

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-09 16:46:05 UTC (post 2130705554733682972)
> Neuralink documentary by Ashlee Vance https://t.co/YHgaNTDvmG

No matching launch in the next 10 minutes.

## @MrBeast 2026-12-09 17:32:34 UTC (post 2130717251494162783)
> For 1,500 years nobody played games here. UNTIL NOW. Beast Games: World Champions drops December 16 on Prime Video https://t.co/lIQ8spDuhG

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-09 17:39:12 UTC (post 2130718923242844559)
> Here are my thoughts: - ETH will outperform BTC - Altseason is coming - It will be more concentrated than ever - The biggest Altcoin of this

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| Memecoin | memecoin | missed | missed | missed | missed | – | no |
| ALTCOIN | altcoin | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 9 s | Memecoin | Memecoin | memecoin | price not recorded |  |  |  |  |
| 13 s | ALTCOIN | ALTCOIN | altcoin | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-09 18:27:05 UTC (post 2130730970567639416)
> Traders with a low following have never had opportunities this good Since inception, smaller accounts have taken more of the Callout Rewards

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| CALLOUT | callout, rewards | +0%, no liq @1.5m | +0%, no liq @5.8m | +0%, no liq @15.6m | +0%, no liq @60.2m | – | no |
| LOW | following, low | +0%, no liq @1.5m | +0%, no liq @5.8m | -7%, no liq @15.6m | -7%, no liq @60.2m | – | no |
| smol | trader | +0%, no liq @1.2m | -3%, no liq @5.5m | -14%, no liq @15.3m | -14%, no liq @61.0m | – | no |
| smol | trader | missed | missed | missed | missed | – | no |
| smol | trader | +0%, no liq @1.6m | +8%, no liq @6.0m | -1%, no liq @15.8m | -1%, no liq @60.4m | – | no |
| CAT | callout | missed | missed | missed | missed | – | no |
| CALLOUT | callout | +0%, no liq @1.9m | +6%, no liq @5.2m | -3%, no liq @16.1m | -3%, no liq @60.6m | – | no |
| PQPI | post | +0%, no liq @1.0m | +0%, no liq @5.4m | -0%, no liq @15.2m | -0%, no liq @60.8m | – | no |
| PQPC | post | missed | missed | missed | missed | – | no |
| PQPI | post | missed | missed | missed | missed | – | no |
| SMALL | accounts | +0%, no liq @1.8m | +0%, no liq @5.1m | -7%, no liq @15.9m | -7%, no liq @60.5m | – | no |
| PQP | post | +0%, no liq @1.6m | +0%, no liq @5.9m | +0%, no liq @15.7m | +0%, no liq @60.2m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 2 s | CALLOUT | Callout Rewards | callout, rewards | price not recorded |  |  |  |  |
| 3 s | LOW | low following | following, low | price not recorded |  |  |  |  |
| 19 s | smol | smol trader | trader | price not recorded |  |  |  |  |
| 22 s | smol | smol trader | trader | price not recorded |  |  |  |  |
| 58 s | smol | smol trader | trader | price not recorded |  |  |  |  |
| 142 s | CAT | Callout and Tail | callout | price not recorded |  |  |  |  |
| 171 s | CALLOUT | Official Callout Coin | callout | price not recorded |  |  |  |  |
| 290 s | PQPI | Post Quantum Private Inu | post | price not recorded |  |  |  |  |
| 296 s | PQPC | Post Quantum Private Cat | post | price not recorded |  |  |  |  |
| 331 s | PQPI | Post Quantum Private DIH | post | price not recorded |  |  |  |  |
| 504 s | SMALL | Small Accounts | accounts | price not recorded |  |  |  |  |
| 520 s | PQP | Post Quantum Puppy | post | price not recorded |  |  |  |  |

## @elonmusk 2026-12-09 19:08:35 UTC (post 2130741417173721393)
> Well said https://t.co/iKykQrPXJw

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-09 20:15:36 UTC (post 2130758279760658648)
> SPX6900 will be so big that it will cause ETH to flip BTC due to the raw insatiable demand for an Ethereum based memecoin called SPX6900 htt

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-09 20:57:29 UTC (post 2130768822470852656)
> i dont think he couldve been any more hawkish than that i mean jeez

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 7 s | HAWKISH | hawkish | hawkish | price not recorded |  |  |  |  |
| 8 s | HAWKISH | hawkish | hawkish | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-09 21:01:14 UTC (post 2130769766348398675)
> the fabled long crypto short equities trade can we pull it off again lets see

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-09 21:01:22 UTC (post 2130769798858715192)
> gold is ripping

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 8 s | GI | Gold Inu | gold | price not recorded |  |  |  |  |
| 23 s | GI | Gold Inu | gold | price not recorded |  |  |  |  |
| 43 s | PISS | Liquid gold | gold | price not recorded |  |  |  |  |
| 52 s | PISS | Liquid gold | gold | price not recorded |  |  |  |  |
| 113 s | Gold | Gold Diggers | gold | price not recorded |  |  |  |  |
| 411 s | GOLD BULL | THE GOLD BULL | gold | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-09 21:02:38 UTC (post 2130770118367940792)
> if this presser happened while bitcoin was at 80k i wouldve max shorted, HOWEVER, it is -50% in a month and ppl are saying its dead because 

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 23 s | PRAYCOIN | BUY AND PRAY | pray | price not recorded |  |  |  |  |
| 117 s | BAP | Buy & Pray | pray | price not recorded |  |  |  |  |

## @toly 2026-12-09 21:17:54 UTC (post 2130773958278734245)
> 👑👑👑 https://t.co/wlSq2zBJTs

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-09 21:27:59 UTC (post 2130776497015398789)
> The block0 fee has only been live for a few days, and we transparently didn't see any reason for a 1% fee to have an impact on block0 snipin

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| BLOCK0 | block0 | +0%, no liq @2.1m | +6%, no liq @5.3m | -3%, no liq @15.2m | -3%, no liq @60.9m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 2 s | BLOCK0 | Block0 | block0 | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-09 21:31:20 UTC (post 2130777338669666475)
> what are the top 5 alts going to be in 2027? https://t.co/CCXtYF5PkD

No matching launch in the next 10 minutes.

## @toly 2026-12-09 21:48:35 UTC (post 2130781679484879190)
> 😭😭😭 https://t.co/TMqAx1GAi7

No matching launch in the next 10 minutes.

## @toly 2026-12-09 21:55:32 UTC (post 2130783429872787666)
> AI boom is causing demand side inflation =&gt; fed raises rates =&gt; credit tightens =&gt; businesses use AI more to cut costs =&gt; AI boo

No matching launch in the next 10 minutes.

## @toly 2026-12-09 22:06:52 UTC (post 2130786282515411053)
> Fed is raising raises, solana is giving you back some rent money https://t.co/WSTZaeG6ki

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 5 s | RENT | Rent Coin | rent | -38% | -38% | -38% | -38% | +0% (0 s) |

## @toly 2026-12-09 22:08:14 UTC (post 2130786626494398652)
> 1) what https://t.co/RDNJPfE7TG

No matching launch in the next 10 minutes.

## @MrBeast 2026-12-09 22:39:46 UTC (post 2130794561018769605)
> If you’re a UGC creator or clipper, check out https://t.co/LI3znw7Xlh. We help you find brands that’ll pay you to post! https://t.co/i8YJ6Ro

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| creatore | creator | +0%, no liq @1.1m | +0%, no liq @5.5m | +0%, no liq @15.4m | +0%, no liq @60.4m | – | no |
| creatore | creator | +0%, no liq @2.0m | +0%, no liq @5.3m | +0%, no liq @15.1m | +0%, no liq @60.1m | – | no |
| creatore | creator | +0%, no liq @1.3m | -92%, no liq @5.7m | -92%, no liq @15.6m | -92%, no liq @60.5m | – | no |
| creatore | creator | +0%, no liq @1.6m | -50%, no liq @6.0m | -50%, no liq @15.8m | -50%, no liq @60.8m | – | no |
| creatore | creator | +0%, no liq @1.4m | +98%, no liq @5.8m | +98%, no liq @15.7m | +98%, no liq @60.6m | – | no |
| PQC | post | +0%, no liq @1.6m | -0%, no liq @6.0m | -1%, no liq @16.0m | -3%, no liq @60.8m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 0 s | creatore | the creator | creator | price not recorded |  |  |  |  |
| 81 s | creatore | the creator | creator | price not recorded |  |  |  |  |
| 120 s | creatore | the creator | creator | price not recorded |  |  |  |  |
| 169 s | creatore | the creator | creator | price not recorded |  |  |  |  |
| 245 s | creatore | the creator | creator | price not recorded |  |  |  |  |
| 365 s | PQC | Post Quantum Cat | post | price not recorded |  |  |  |  |

## @toly 2026-12-10 00:49:58 UTC (post 2130827326313333180)
> 🤯🤯🤯 https://t.co/grJazMYMMy

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-10 01:03:58 UTC (post 2130830849767829834)
> There is recently strong mood for greater than 128 bit security in Ethereum. It's worth following through on the full set of implications of

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-10 04:25:35 UTC (post 2130881588183580982)
> 419 million accounts. 🔻 https://t.co/5TvQhRYXAz

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-10 04:37:14 UTC (post 2130884522455552189)
> hyperliquid has held previous range lows area of low 50s extremely well during this selloff, didnt make a lower low when btc went -30% in 3 

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| $BTC | btc | +0%, no liq @1.3m | +1%, no liq @5.7m | -1%, no liq @15.5m | -1%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 492 s | $BTC | BITCOIN COMEBACK | btc | price not recorded |  |  |  |  |

## @elonmusk 2026-12-10 08:04:52 UTC (post 2130936776105828399)
> Compliment sandwich 😂 https://t.co/3PmjGojpX6

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| CSAN | compliment, sandwich | +0%, no liq @1.6m | -3%, no liq @5.9m | -3%, no liq @15.8m | -10%, no liq @60.3m | – | no |
| CS | compliment, sandwich | +0%, no liq @1.6m | -6%, no liq @5.9m | -6%, no liq @15.8m | -6%, no liq @60.3m | – | no |
| Sandwich | sandwich | +0%, no liq @1.5m | +0%, no liq @5.9m | +0%, no liq @15.7m | +0%, no liq @60.3m | – | no |
| SANDWICH | compliment, sandwich | +0%, no liq @1.5m | -13%, no liq @5.9m | -18%, no liq @15.7m | -18%, no liq @60.3m | – | no |
| SANDWICH | compliment, sandwich | +0%, no liq @1.4m | +0%, no liq @5.7m | -1%, no liq @15.6m | -1%, no liq @60.1m | – | no |
| CSAN | compliment, sandwich | missed | missed | missed | missed | – | no |
| CSAN | compliment, sandwich | missed | missed | missed | missed | – | no |
| Compliment | compliment, sandwich | +0%, no liq @1.8m | +0%, no liq @5.0m | +0%, no liq @15.9m | +0%, no liq @60.5m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 2 s | CSAN | Compliment Sandwich | compliment, sandwich | price not recorded |  |  |  |  |
| 2 s | CS | Compliment Sandwich | compliment, sandwich | price not recorded |  |  |  |  |
| 6 s | SANDWICH | Compliment Sandwich | compliment, sandwich | price not recorded |  |  |  |  |
| 6 s | Sandwich | The Sandwich Heist | sandwich | price not recorded |  |  |  |  |
| 15 s | SANDWICH | Compliment sandwich | compliment, sandwich | -14% | -14% | -14% | -14% | +33% (0 s) |
| 79 s | CSAN | Compliment Sandwich | compliment, sandwich | price not recorded |  |  |  |  |
| 186 s | CSAN | Compliment Sandwich | compliment, sandwich | price not recorded |  |  |  |  |
| 252 s | Compliment | Sandwich | compliment, sandwich | price not recorded |  |  |  |  |

## @cz_binance 2026-12-10 08:43:03 UTC (post 2130946383326876062)
> The real story emerges after all the FUD, and all that damage. https://t.co/yGWcJx2IQK

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-10 08:45:00 UTC (post 2130946873343324448)
> Stablecoins on TRON. 🔻 https://t.co/R9IUaPvhjz

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-10 09:32:29 UTC (post 2130958822630207692)
> 从2018年坚持在全球做公益与慈善已经有八年时间了。 https://t.co/jz6Q8IpyEA

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-10 11:04:29 UTC (post 2130981975980904876)
> The best investments of the future will look like noticing an emerging new religion before its popularity 1000x’s.

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| Religion | religion | +0%, no liq @1.8m | -4%, no liq @5.0m | -4%, no liq @15.9m | -4%, no liq @60.5m | – | no |
| RELIGION | religion | +0%, no liq @1.6m | -4%, no liq @5.9m | -4%, no liq @15.7m | -6%, no liq @60.3m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 51 s | Religion | Religion Coin | religion | +0% | -53% | -53% | -53% | +41% (17 s) |
| 323 s | RELIGION | Religion Coin | religion | -44% | -47% | -47% | -47% | +14% (4 s) |

## @saylor 2026-12-10 12:33:57 UTC (post 2131004491939901531)
> If you want to ride the rocket, you have to pull the Gs.

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| CHAROC | rocket | +0%, no liq @2.2m | +0%, no liq @5.5m | +0%, no liq @15.3m | +0%, no liq @61.0m | – | no |
| Rocket | rocket | +0%, no liq @2.1m | -9%, no liq @5.3m | -29%, no liq @15.2m | -35%, no liq @60.9m | – | no |
| Rocket | rocket | +0%, no liq @1.9m | +0%, no liq @5.1m | +0%, no liq @16.0m | +0%, no liq @60.7m | – | no |
| DOOROC | rocket | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.0m | +0%, no liq @60.7m | – | no |
| DOOROC | rocket | +0%, no liq @1.4m | +0%, no liq @5.8m | +0%, no liq @15.6m | +0%, no liq @60.2m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 9 s | CHAROC | Chaotic Rocket | rocket | price not recorded |  |  |  |  |
| 19 s | Rocket | Rocketcoin | rocket | price not recorded |  |  |  |  |
| 31 s | Rocket | Rocketcoin | rocket | price not recorded |  |  |  |  |
| 93 s | DOOROC | Doomed Rocket | rocket | price not recorded |  |  |  |  |
| 188 s | DOOROC | Doomed Rocket | rocket | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-10 13:14:06 UTC (post 2131014595565305911)
> The people who do best during the bull market are the ones who are buying during the bear market. It's simple as that.

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| JASON | simple | +0%, no liq @1.2m | -7%, no liq @5.5m | -7%, no liq @15.4m | -7%, no liq @60.0m | – | no |
| BULL | bull | +0%, no liq @1.6m | -45%, no liq @5.9m | -45%, no liq @15.7m | -45%, no liq @60.5m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 406 s | JASON | Just A Simple Original Narrative | simple | price not recorded |  |  |  |  |
| 581 s | BULL | The Orange Bull | bull | price not recorded |  |  |  |  |

## @cz_binance 2026-12-10 13:36:23 UTC (post 2131020204042064364)
> 💯 https://t.co/46VRA2mpoZ

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-10 15:37:07 UTC (post 2131050587810672767)
> You have to HODL to Win. But that’s not enough. You also have to HODL *the right thing* So what SHOULD YOU HOLD? There are different kinds o

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| HODL | hodl | +0%, no liq @1.4m | -37%, no liq @5.8m | -37%, no liq @17.0m | -37%, no liq @60.6m | – | no |
| REVENUE | revenue | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 2 s | HODL | HODL | hodl | price not recorded |  |  |  |  |
| 17 s | REVENUE | Revenue coin | revenue | price not recorded |  |  |  |  |

## @VitalikButerin 2026-12-10 15:38:03 UTC (post 2131050822008263015)
> At the ACD that just finished, core devs agreed on removing non-critical EIPs from H*, to clear the way for a fast path upgrade to PQAI cons

No matching launch in the next 10 minutes.

## @MrBeast 2026-12-10 16:17:40 UTC (post 2131060789532573748)
> THE NATIONS COMPETING IN BEAST GAMES WORLD CHAMPIONS! WHO DO YOU WANT TO WIN? Afghanistan Albania Algeria American Samoa Andorra Angola Anti

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| BG | beast, games | +0%, no liq @1.2m | -0%, no liq @5.5m | -0%, no liq @15.3m | -0%, no liq @60.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 164 s | PROJECTW | Project World | world | price not recorded |  |  |  |  |
| 418 s | BG | beast games | beast, games | price not recorded |  |  |  |  |

## @MrBeast 2026-12-10 16:24:17 UTC (post 2131062455753420957)
> THE NATIONS COMPETING IN BEAST GAMES WORLD CHAMPIONS! WHO DO YOU WANT TO WIN? Afghanistan Albania Algeria American Samoa Andorra Angola Anti

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 21 s | BG | beast games | beast, games | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-10 16:33:48 UTC (post 2131064853251158095)
> The $1,000,000 Christmas Comp is LIVE 🎄🏆 Use up to $10k to compete for $1,000,000 in prizes. The Top 30 eligible traders with the highest sp

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| Christmas | christmas, comp | +0%, no liq @1.7m | +7%, no liq @6.0m | -3%, no liq @15.8m | -3%, no liq @60.6m | – | no |
| XMASTREE | christmas | +0%, no liq @1.4m | +0%, no liq @5.8m | -69%, no liq @15.6m | -69%, no liq @60.3m | – | no |
| CHR | christmas | +0%, no liq @1.2m | +1%, no liq @5.6m | -0%, no liq @15.4m | -0%, no liq @60.1m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 7 s | Christmas | Christmas Comp | christmas, comp | price not recorded |  |  |  |  |
| 134 s | NBC100 | NBC100: The Live Celebration | live | price not recorded |  |  |  |  |
| 232 s | BIG | go big or go home | home | price not recorded |  |  |  |  |
| 241 s | NBC100 | NBC100: The Live Celebration | live | price not recorded |  |  |  |  |
| 350 s | XMASTREE | The Crypto Christmas Tree | christmas | price not recorded |  |  |  |  |
| 427 s | CHR | Christmas | christmas | price not recorded |  |  |  |  |
| 465 s | NBC100 | NBC100: The Live Celebration | live | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-10 16:33:50 UTC (post 2131064858225602824)
> To join, open the leaderboard tab in the Pumpfun app, tap the trophy icon and sign up. The Top 30 eligible traders win: 🥇 $300,000 🥈 $150,00

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-10 16:33:58 UTC (post 2131064894632157542)
> How your $10k comp balance works You trade with your own money and keep using your normal Pumpfun balance as usual. Check "Count in comp" on

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| Cutebob | check | +0%, no liq @2.1m | +0%, no liq @5.4m | +0%, no liq @15.2m | +0%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 36 s | Cutebob | CHECK THE # OF TIKTOK OG 6d ago | check | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-10 16:33:59 UTC (post 2131064899044577652)
> Rules Traders are ranked by total spot PnL (realized + unrealized) at the end of the competition. Perps, prediction markets &amp; packs PnL 

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-10 16:34:00 UTC (post 2131064903494668575)
> The competition ends Thursday, December 24 at 16:00 UTC. You can join at any point before it ends. 18+. Not available in the UK or other res

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-10 16:34:03 UTC (post 2131064916354445359)
> https://t.co/jnwHiB2EAy

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-10 17:22:18 UTC (post 2131077055324487750)
> literally a once in a lifetime moment during the final minute of the last spot trading competition on Pumpfun shoutout @tofikyeah &amp; @tar

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| TARZAN | tarzan | +0%, no liq @1.4m | -1%, no liq @5.8m | -1%, no liq @15.6m | -4%, no liq @60.3m | – | no |
| MCAFEE | literally | +0%, no liq @1.5m | +0%, no liq @5.8m | +0%, no liq @15.6m | +0%, no liq @60.3m | – | no |
| MCAFEE | literally | +0%, no liq @1.5m | +0%, no liq @5.8m | +0%, no liq @15.6m | +0%, no liq @60.3m | – | no |
| NAP | trading | +0%, no liq @1.1m | -99%, no liq @5.5m | -99%, no liq @15.3m | -99%, no liq @61.1m | – | no |
| CCR | christmas, competition | +0%, no liq @1.1m | +66%, no liq @5.5m | +76%, no liq @15.3m | +76%, no liq @61.0m | – | no |
| 1 | once | +0%, no liq @1.2m | -64%, no liq @5.6m | -64%, no liq @15.4m | -64%, no liq @60.1m | – | no |
| 1 | once | +0%, no liq @1.1m | -0%, no liq @5.5m | -0%, no liq @15.3m | -0%, no liq @60.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 57 s | TARZAN | Pumpchan | tarzan | price not recorded |  |  |  |  |
| 71 s | TMWL | Test Multi Wallet Live | live | +0% | +0% | +0% | +0% | +0% (0 s) |
| 120 s | MCAFEE | McAfee literally posted it | literally | price not recorded |  |  |  |  |
| 120 s | MCAFEE | McAfee literally posted it | literally | price not recorded |  |  |  |  |
| 468 s | NAP | trading school | trading | price not recorded |  |  |  |  |
| 469 s | CCR | Christmas Competition Runner | christmas, competition | price not recorded |  |  |  |  |
| 527 s | 1 | You only have to get rich once | once | price not recorded |  |  |  |  |
| 598 s | 1 | You only have to get rich once | once | price not recorded |  |  |  |  |

## @a1lon9 2026-12-10 17:22:19 UTC (post 2131077062320595357)
> Join the next one, live NOW! https://t.co/wydicdPimb

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 70 s | TMWL | Test Multi Wallet Live | live | +0% | +0% | +0% | +0% | +0% (0 s) |

## @MustStopMurad 2026-12-10 17:41:52 UTC (post 2131081981287121114)
> The bear market is coming to an end.

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| Nongdamgom | bear | +0%, no liq @1.2m | -39%, no liq @5.6m | -50%, no liq @15.4m | -53%, no liq @60.1m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 464 s | Nongdamgom | Dancing Bear | bear | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-10 20:28:39 UTC (post 2131123954639376464)
> The single biggest opportunity in the history of Crypto is hiding in plain sight. Will you capture it, or let it slip? credit: @STPC_Pro htt

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-10 21:59:51 UTC (post 2131146902490280300)
> https://t.co/NFmFcss4ju

No matching launch in the next 10 minutes.

