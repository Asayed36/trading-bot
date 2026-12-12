# X posts and the pump.fun launches after them

Measurement only (screener/xposts_report.py), written 2026-12-12 16:08 UTC, the last 7 days. For each post, the new launches in the 10 minutes after it whose name or symbol matches a word of the post. Price moves are from the first recorded price (5 s after the launch) and exist only for the launches the launch recorder followed (qualified launches and a 2% sample); a match is not a cause.

310 post(s), 424 matching launch(es).

## Ticker mentions

Recording only (screener/xmentions.py), the last 7 days. Cashtags, Solana and EVM addresses in the saved posts (at most 5 a post), each looked up once on DexScreener (only a pair that is traded; "no traded pair" when none is), $BTC, $ETH and $SOL from the Binance minute log. Changes are from the price at the first check (not the post's own time); BTC is over the same real times, from the once-a-minute price log. "large": BTC, ETH, SOL, BNB, XRP, DOGE or above $5 billion. A handful of mentions says nothing yet; a mention is not a cause.

9 mention(s) in 6 post(s): 6 identified, 3 no traded pair.

Corrected here from the saved files (2 mention(s) recorded before the 2026-12-06 fix, when the most liquid pair was taken even if nobody traded it, so its price never moved and every change read 0.00%): 0 $BTC/$ETH/$SOL mention(s) recomputed from the Binance minute log at the same times; 2 on an untraded pool now counted as "no traded pair" (left out of the averages: the saved data cannot say what a traded pair did).

| Account | Coins | Mentions | 5m coin avg / median (n) | 5m BTC avg / median | 15m coin avg / median (n) | 15m BTC avg / median | 60m coin avg / median (n) | 60m BTC avg / median |
|---|---|---|---|---|---|---|---|---|
| @blknoiz06 | large | 1 | –, 1 missed | – | -0.15% / -0.15% (1) | -0.15% / -0.15% | +0.70% / +0.70% (1) | +0.70% / +0.70% |
| @blknoiz06 | small | 3 | +1.91% / +1.91% (2), 1 missed | +0.13% / +0.13% | +0.96% / +0.96% (2), 1 missed | +0.10% / +0.10% | +3.70% / +3.70% (2), 1 missed | +1.11% / +1.11% |
| @saylor | large | 1 | +0.08% / +0.08% (1) | +0.08% / +0.08% | -0.54% / -0.54% (1) | -0.54% / -0.54% | -0.20% / -0.20% (1) | -0.20% / -0.20% |
| @saylor | small | 1 | +0.14% / +0.14% (1) | +0.08% / +0.08% | -1.04% / -1.04% (1) | -0.54% / -0.54% | -0.48% / -0.48% (1) | -0.20% / -0.20% |

Latest mentions (newest first; candidates = different tokens with that symbol in DexScreener's search answer, so more than 1 means the ticker is ambiguous):

| Posted (UTC) | Account | Mention | Coin | Candidates | Large | First check after | 1 h change at first check | 5m | 15m | 60m | 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-11 00:07 | @blknoiz06 | $ANT | ANT (bsc) | 10 | no | 1.3 min | +0.1% | +0.0% | -0.0% | -0.1% | -0.1% |
| 2026-12-10 23:51 | @blknoiz06 | $BTC | BTC (binance) | 1 | yes | 10.9 min | +0.2% | missed | -0.1% | +0.7% | -0.1% |
| 2026-12-07 21:11 | @blknoiz06 | $ANT | ANT (robinhood) | 9 | no | 171.1 min | -2.0% | missed | missed | missed | +4.3% |
| 2026-12-07 13:02 | @saylor | $STRC | no traded pair | 3 | – | – | – | – | – | – | – |
| 2026-12-07 13:02 | @saylor | $MSTR | MSTR (robinhood) | 14 | no | 1.3 min | -1.9% | +0.1% | -1.0% | -0.5% | +0.9% |
| 2026-12-07 13:02 | @saylor | $BTC | BTC (binance) | 1 | yes | 1.3 min | -1.3% | +0.1% | -0.5% | -0.2% | +1.8% |
| 2026-12-07 04:27 | @blknoiz06 | $ANSEM | ANSEM (solana) | 20 | no | 0.7 min | +1.0% | +3.8% | +1.9% | +7.5% | +28.0% |
| 2026-12-05 05:08 | @blknoiz06 | $ZEC | no traded pair: ZEC (solana) | 21 | no | 1.7 min | – | – | – | – | – |
| 2026-12-05 05:08 | @blknoiz06 | $HYPE | no traded pair: HYPE (solana) | 30 | no | 1.7 min | – | – | – | – | – |

## Posts seen late

The last 7 days: per account, the posts saved more than 3 minutes after they were posted, and why; and the rounds (one every 120 s) it was not asked, and why. An account skipped for the per-account limit starts again from that moment the next day: the posts it made meanwhile are not read at all, so they are not in the late count. 'not recorded': saved before the reasons were recorded (2026-11-20).

| Account | Posts saved | Seen late | Why late | Rounds not asked (why) |
|---|---|---|---|---|
| @a1lon9 | 17 | 0 | – | – |
| @blknoiz06 | 48 | 35 | 35 other | 4809: 4809 per-account limit |
| @cz_binance | 27 | 0 | – | 1: 1 X error or pause |
| @elonmusk | 50 | 33 | 33 other | 4484: 4484 per-account limit |
| @justinsuntron | 33 | 3 | 3 other | 761: 761 per-account limit |
| @mrbeast | 6 | 0 | – | – |
| @muststopmurad | 36 | 0 | – | 1: 1 X error or pause |
| @pumpfun | 26 | 2 | 2 other | 414: 414 per-account limit |
| @saylor | 12 | 0 | – | – |
| @toly | 48 | 36 | 36 other | 4883: 4882 per-account limit, 1 X error or pause |
| @vitalikbuterin | 19 | 2 | 2 other | 562: 562 per-account limit |

## Posts and the launches after them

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

## @elonmusk 2026-12-10 09:35:57 UTC (post 2130959696656031982)
> Tesla FSD allows you to arrive at your destination with no driver fatigue. It’s a big deal. https://t.co/9E37ZnfMvS

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 9 s | ALLOWS | Fsd Allows Arrive | allows, arrive | price not recorded |  |  |  |  |
| 35 s | FSD | Full Sending Door | fsd | price not recorded |  |  |  |  |
| 103 s | FSD | Fully Shiba Driven | fsd | price not recorded |  |  |  |  |
| 145 s | Tcat | Tesla Cat | tesla | price not recorded |  |  |  |  |
| 150 s | Tcat | Tesla Cat | tesla | price not recorded |  |  |  |  |

## @elonmusk 2026-12-10 09:38:20 UTC (post 2130960295254450378)
> We put a lot of effort into ensuring Robotaxi does not run over your pets https://t.co/hTw5ZJ2qXL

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

## @elonmusk 2026-12-10 18:07:50 UTC (post 2131088514662240600)
> Wow https://t.co/PHjHUiHcvo

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-10 18:08:07 UTC (post 2131088587718525389)
> $5 https://t.co/9M65RVIFcE

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-10 20:28:39 UTC (post 2131123954639376464)
> The single biggest opportunity in the history of Crypto is hiding in plain sight. Will you capture it, or let it slip? credit: @STPC_Pro htt

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-10 20:50:28 UTC (post 2131129443653710006)
> BREAKING: Old Bitcoin Forum account reveals Clavicular was an early contributor on the site, the same one Satoshi communicated through. His 

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 4 s | CLAVICULAR | Clavicular | clavicular | price not recorded |  |  |  |  |
| 4 s | Clavicular | Clavicular | clavicular | price not recorded |  |  |  |  |
| 5 s | CLAVICULAR | Clavicular Nakamoto | clavicular | price not recorded |  |  |  |  |
| 5 s | CLAVICULAR | Clavicular | clavicular | price not recorded |  |  |  |  |
| 7 s | Clavicular | The Market Mover | clavicular | price not recorded |  |  |  |  |
| 16 s | SATOSHI | Bradenpeters | satoshi | price not recorded |  |  |  |  |
| 26 s | CLAVICULAR | Satoshi Nakamoto | clavicular, satoshi | price not recorded |  |  |  |  |
| 30 s | CLAVICULAR | Satoshi Nakamoto | clavicular, satoshi | price not recorded |  |  |  |  |
| 54 s | CLAV | Satoshi Nakamoto | satoshi | price not recorded |  |  |  |  |
| 84 s | Satoshi | I Am Satoshi | satoshi | price not recorded |  |  |  |  |
| 97 s | Satoshi | Len Sassaman and Hal Finney | satoshi | price not recorded |  |  |  |  |
| 115 s | Satoshi | Branden Peters | satoshi | price not recorded |  |  |  |  |
| 197 s | SUNMAXX | Satoshi Sunmaxing | satoshi | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-10 21:21:04 UTC (post 2131137145943265566)
> remember to remain an optimist

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 5 s | optimist | optimist | optimist | price not recorded |  |  |  |  |
| 31 s | OPTIMIST | Delusional Optimist | optimist | price not recorded |  |  |  |  |
| 518 s | OptimistCoin | OPTIMIST | optimist | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-10 21:29:51 UTC (post 2131139353925890392)
> trading the beginning of 2026 vs. trading the end of 2026 https://t.co/Y520Qp9KMe

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-10 21:32:45 UTC (post 2131140083499593773)
> IT'S OVER...AGAIN w/ @banks - Presented by @Polymarket https://t.co/MSzmHqShKn

No matching launch in the next 10 minutes.

## @toly 2026-12-10 21:33:37 UTC (post 2131140303814119519)
> 🇺🇸🇺🇸🇺🇸 https://t.co/9uxOKquxUu

No matching launch in the next 10 minutes.

## @toly 2026-12-10 21:34:48 UTC (post 2131140601320263710)
> Open weight models are the political platform of the After Party and are protected political speech. https://t.co/hgQnTFxQFz

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 32 s | OWM | Open Weight Model | open, weight | price not recorded |  |  |  |  |
| 34 s | OWM | Open Weight Model | open, weight | price not recorded |  |  |  |  |
| 43 s | OWM | Open Weight Model | open, weight | price not recorded |  |  |  |  |
| 50 s | Oscar | Oscar's Pajama Party | party | +65% | -66% | -66% | -66% | +130% (34 s) |

## @a1lon9 2026-12-10 21:59:51 UTC (post 2131146902490280300)
> https://t.co/NFmFcss4ju

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-10 22:03:48 UTC (post 2131147900080275644)
> Your questions, answered https://t.co/lVKyF7PNiN

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-10 23:08:18 UTC (post 2131164129784115474)
> who was a more famous person

No matching launch in the next 10 minutes.

## @toly 2026-12-10 23:22:31 UTC (post 2131167708645671009)
> 🇺🇸🇺🇸🇺🇸 https://t.co/Gis6Q13iqT

No matching launch in the next 10 minutes.

## @toly 2026-12-10 23:29:16 UTC (post 2131169405484818639)
> 1:3 implementation to proof ratio now in actual protocols https://t.co/ZVGAbJOjpg

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-10 23:51:28 UTC (post 2131174991899312199)
> my long-term thesis on Bitcoin hasn't changed early Bitcoin holders taking profits into institutional demand makes sense after generating ge

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| GOLDINU | gold | missed | +0%, no liq @6.8m | +0%, no liq @15.5m | +0%, no liq @60.2m | – | no |
| BTG | better, gold | missed | +0%, no liq @6.3m | +1%, no liq @15.0m | -24%, no liq @60.8m | – | no |
| Anime | bitcoin | +0%, no liq @2.3m | -82%, no liq @5.5m | -86%, no liq @15.4m | -86%, no liq @61.0m | – | no |
| BTC2 | bitcoin | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 238 s | GOLDINU | Gold Inu | gold | price not recorded |  |  |  |  |
| 268 s | BTG | BETTER THAN GOLD | better, gold | price not recorded |  |  |  |  |
| 511 s | Anime | Anime Bitcoin | bitcoin | price not recorded |  |  |  |  |
| 574 s | BTC2 | Bitcoin 2 | bitcoin | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-11 00:07:00 UTC (post 2131178901854630143)
> still heavily short $ANT from $118-$119 and holding puts, i expect the stock to go significantly lower on Solana, i agree with @goodalexande

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| QMC | quantum | +0%, no liq @1.7m | +0%, no liq @6.1m | +0%, no liq @15.8m | +0%, no liq @60.4m | – | no |
| SHRINCSnet | post, quantum | +0%, no liq @1.8m | -0%, no liq @5.1m | -2%, no liq @16.0m | -2%, no liq @60.6m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 268 s | QMC | Quantum Moon Coin | quantum | price not recorded |  |  |  |  |
| 523 s | SHRINCSnet | Post-Quantum Signet | post, quantum | price not recorded |  |  |  |  |

## @toly 2026-12-11 00:12:20 UTC (post 2131180244002595316)
> Super intelligence doesn’t exist, if it actually existed it would make no difference who asks this question and who answers https://t.co/2ir

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| Intelligence | intelligence | +0%, no liq @1.3m | +0%, no liq @5.7m | -22%, no liq @15.4m | -22%, no liq @60.0m | – | no |
| SS | super | +0%, no liq @1.1m | +20%, no liq @5.4m | +20%, no liq @15.2m | +20%, no liq @60.9m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 38 s | Intelligence | Intelligence | intelligence | price not recorded |  |  |  |  |
| 313 s | SS | Super Shark | super | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-11 00:43:59 UTC (post 2131188210223198663)
> Today, the California federal court overseeing my case against World Liberty Financial said that World Liberty and its lawyers had been reck

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-11 00:45:31 UTC (post 2131188595478454666)
> 美国联邦法官刚刚追究了 World Liberty Financial 及其律师的责任。 今天，审理我案件的加州联邦法院认定：World Liberty 及其律师隐瞒公司的外国公民身份，属于鲁莽行为。他们曾想把我的案子强行推进秘密仲裁，法院命令他们赔付我为此花的费用。 事情是这样

No matching launch in the next 10 minutes.

## @toly 2026-12-11 00:58:09 UTC (post 2131191773427077390)
> Omg. https://t.co/bMJP0WQvOf https://t.co/kX9XrCQbDa

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-11 01:57:44 UTC (post 2131206770555334997)
> Good reminder that anyone can just pop in and provide some helpful analysis! https://t.co/YwqEP99n6X

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| ANALYSIS | analysis, helpful, provide | +0%, no liq @1.4m | +0%, no liq @6.0m | +0%, no liq @15.8m | +0%, no liq @60.3m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 171 s | ANALYSIS | Provide Helpful Analysis | analysis, helpful, provide | price not recorded |  |  |  |  |

## @elonmusk 2026-12-11 04:07:34 UTC (post 2131239442853892562)
> Bravo, Gwynne! https://t.co/n2u0Yi0aRt

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| GWYNNE | bravo, gwynne | +0%, no liq @1.4m | +0%, no liq @5.7m | +0%, no liq @15.5m | +0%, no liq @61.1m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 416 s | GWYNNE | Bravo Gwynne | bravo, gwynne | price not recorded |  |  |  |  |

## @cz_binance 2026-12-11 04:43:22 UTC (post 2131248450809528627)
> 2,500,000 kids study with @GiggleAcademy. Free education. No ads, No premium features. No charges. Accessible to all. https://t.co/1agNG7MMK

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-11 06:34:47 UTC (post 2131276493699657847)
> It’s awesome https://t.co/IqoF9vEpw1

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| AWESOME | awesome | +0%, no liq @1.3m | +0%, no liq @5.6m | +0%, no liq @15.6m | +0%, no liq @60.0m | – | no |
| AWESOME | awesome | +0%, no liq @2.7m | +0%, no liq @6.0m | +0%, no liq @15.8m | +0%, no liq @60.2m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 9 s | AWESOME | Awesome | awesome | price not recorded |  |  |  |  |
| 388 s | AWESOME | Its Awesome | awesome | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-11 06:49:58 UTC (post 2131280313292841449)
> Formal publication is not a prerequisite. #JustinSunPrize https://t.co/O9JxXj1XeG

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-11 06:59:10 UTC (post 2131282627336511760)
> Decentralized but united. https://t.co/IXu23JKq3F

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| UNITED | decentralized, united | +0%, no liq @1.1m | -0%, no liq @5.4m | -0%, no liq @15.2m | -0%, no liq @60.7m | – | no |
| UNITED | decentralized, united | +0%, no liq @1.0m | +0%, no liq @5.3m | +0%, no liq @15.1m | +0%, no liq @60.6m | – | no |
| DECENTRALIZED | decentralized | +0%, no liq @1.6m | +0%, no liq @6.0m | -1%, no liq @15.7m | -1%, no liq @60.2m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 4 s | UNITED | decentralized but united | decentralized, united | price not recorded |  |  |  |  |
| 7 s | UNITED | Decentralized United | decentralized, united | price not recorded |  |  |  |  |
| 36 s | DECENTRALIZED | Decentralized | decentralized | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-11 07:49:57 UTC (post 2131295409490563343)
> https://t.co/YxgG24CoL3

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-11 08:16:48 UTC (post 2131302165012451735)
> slappatop

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-11 08:18:44 UTC (post 2131302650209583200)
> shoku really gave us 50x leverage on the s and pee five hunnid

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-11 08:18:56 UTC (post 2131302699966611753)
> what a guy fr

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-11 08:30:01 UTC (post 2131305489514549420)
> The Pulse: Money Onchain, with @john3gan and @0xPolygon. https://t.co/Byvj5kguqb

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-11 11:01:52 UTC (post 2131343705592545568)
> Cult Memecoins are the most post-AGI ready assets in the entire Crypto Space.

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| CULT | cult, memecoins | +0%, no liq @2.8m | +0%, no liq @6.0m | +0%, no liq @16.0m | -2%, no liq @60.6m | – | no |
| Cult | cult | +0%, no liq @2.5m | -2%, no liq @5.8m | -2%, no liq @15.8m | -2%, no liq @60.3m | – | no |
| CULT | cult | +0%, no liq @1.9m | -48%, no liq @5.1m | -56%, no liq @15.1m | -56%, no liq @60.7m | – | no |
| Cultcoin | cult | +0%, no liq @1.1m | +90%, no liq @5.4m | -49%, no liq @15.4m | -49%, no liq @61.0m | – | no |
| monke | cult | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.2m | +0%, no liq @60.8m | – | no |
| monke | cult | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.2m | +0%, no liq @60.8m | – | no |
| monke | cult | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.2m | +0%, no liq @60.8m | – | no |
| monke | cult | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.2m | +0%, no liq @60.8m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 1 s | CULT | Cult Memecoins | cult, memecoins | price not recorded |  |  |  |  |
| 16 s | Cult | Cult Coin | cult | price not recorded |  |  |  |  |
| 56 s | CULT | Cultcoin | cult | price not recorded |  |  |  |  |
| 103 s | Cultcoin | The Murad Cult | cult | price not recorded |  |  |  |  |
| 378 s | monke | punch pfp cult !! | cult | price not recorded |  |  |  |  |
| 378 s | monke | punch pfp cult !! | cult | price not recorded |  |  |  |  |
| 378 s | monke | punch pfp cult !! | cult | price not recorded |  |  |  |  |
| 379 s | monke | punch pfp cult !! | cult | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-11 12:56:58 UTC (post 2131372672315785294)
> https://t.co/SJVjUmF5cN

No matching launch in the next 10 minutes.

## @saylor 2026-12-11 13:56:15 UTC (post 2131387588422291860)
> Bitcoin is secure. Worry about everything else.

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| BITPE | bitcoin | +0%, no liq @2.5m | -54%, no liq @5.8m | -54%, no liq @15.6m | -54%, no liq @60.3m | – | no |
| BTCSECURE | secure | +0%, no liq @2.1m | -0%, no liq @5.3m | -0%, no liq @15.1m | -0%, no liq @60.9m | – | no |
| btc | bitcoin | +0%, no liq @2.0m | +0%, no liq @5.3m | +0%, no liq @15.1m | +0%, no liq @60.8m | – | no |
| btc | bitcoin | +0%, no liq @1.3m | -0%, no liq @5.7m | -0%, no liq @15.4m | -0%, no liq @60.1m | – | no |
| B | bitcoin | +0%, no liq @1.5m | +22%, no liq @5.8m | -9%, no liq @15.6m | -23%, no liq @60.4m | – | no |
| B | bitcoin | missed | missed | missed | missed | – | no |
| B | bitcoin | +0%, no liq @1.3m | +0%, no liq @5.7m | +0%, no liq @15.4m | +0%, no liq @60.1m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 4 s | BITPE | Bitcoin Pepe | bitcoin | price not recorded |  |  |  |  |
| 229 s | BTCSECURE | BTC SECURE | secure | price not recorded |  |  |  |  |
| 232 s | btc | bitcoin | bitcoin | -96% | -96% | -96% | -96% | +105% (9 s) |
| 275 s | btc | bitcoin | bitcoin | +83% | +83% | +83% | +83% | +860% (19 s) |
| 328 s | B | bitcoin maxxing | bitcoin | price not recorded |  |  |  |  |
| 331 s | B | bitcoin maxxing | bitcoin | price not recorded |  |  |  |  |
| 340 s | B | bitcoin maxxing | bitcoin | -0% | -0% | -0% | -0% | +151% (3 s) |

## @MustStopMurad 2026-12-11 15:09:22 UTC (post 2131405989983424596)
> Crypto will bottom before Stocks.

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-11 17:14:27 UTC (post 2131437469526536660)
> In the coming Bull Run you will be tempted to lose your mind. Many of you will make more money than you’ve ever seen in your life. Be prepar

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| PLOG | greed, peaceful | missed | missed | missed | missed | – | no |
| GREED | always, choose, greed, peaceful | missed | missed | missed | missed | – | no |
| BULL | bull | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.0m | +0%, no liq @60.9m | – | no |
| GUTES | bull | +0%, no liq @1.2m | -0%, no liq @5.6m | -0%, no liq @15.4m | -0%, no liq @60.2m | – | no |
| GUTES | bull | +0%, no liq @2.0m | +0%, no liq @5.2m | -0%, no liq @15.1m | -0%, no liq @61.0m | – | no |
| GUTES | bull | +0%, no liq @1.1m | +0%, no liq @5.5m | +0%, no liq @15.3m | -3%, no liq @60.1m | – | no |
| GUTES | bull | +0%, no liq @1.7m | +7%, no liq @6.0m | -7%, no liq @15.8m | -7%, no liq @60.6m | – | no |
| TTB | bull | +0%, no liq @1.2m | -100%, no liq @5.6m | -100%, no liq @15.4m | -100%, no liq @60.2m | – | no |
| GUTES | bull | +0%, no liq @1.1m | -4%, no liq @5.5m | -4%, no liq @15.3m | -4%, no liq @60.1m | – | no |
| GUTES | bull | +0%, no liq @1.8m | +0%, no liq @5.1m | -1%, no liq @16.0m | -1%, no liq @60.8m | – | no |
| GUTES | bull | +0%, no liq @1.0m | +0%, no liq @5.4m | +0%, no liq @15.2m | +0%, no liq @60.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 15 s | PLOG | Peaceful Life Over Greed | greed, life, peaceful | price not recorded |  |  |  |  |
| 24 s | GREED | Always Choose Peaceful Life Over | always, choose, greed, life, peaceful | price not recorded |  |  |  |  |
| 138 s | BULL | Neon Bull | bull | price not recorded |  |  |  |  |
| 243 s | GUTES | Bull Gutes | bull | price not recorded |  |  |  |  |
| 265 s | GUTES | Bull Gutes | bull | price not recorded |  |  |  |  |
| 317 s | GUTES | Bull Gutes | bull | price not recorded |  |  |  |  |
| 349 s | GUTES | Bull Gutes | bull | price not recorded |  |  |  |  |
| 374 s | TTB | The Tech Bull | bull | price not recorded |  |  |  |  |
| 380 s | GUTES | Bull Gutes | bull | price not recorded |  |  |  |  |
| 473 s | GUTES | Bull Gutes | bull | price not recorded |  |  |  |  |
| 520 s | GUTES | Bull Gutes | bull | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-11 17:32:34 UTC (post 2131442027170836641)
> Day 1 of the $1M Christmas Comp is a wrap 🎄🏆 @ilyunow sits at the top of the leaderboard after spending 19 of the first 24 hours in 1st plac

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| COMP | christmas, comp | +0%, no liq @2.4m | +0%, no liq @5.7m | +0%, no liq @15.5m | +0%, no liq @60.3m | – | no |
| WRAP | wrap | +0%, no liq @2.1m | +0%, no liq @5.3m | +0%, no liq @15.2m | +0%, no liq @61.1m | – | no |
| COMP | christmas, comp | +0%, no liq @2.0m | +0%, no liq @5.2m | +0%, no liq @15.1m | +0%, no liq @60.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 5 s | COMP | Christmas Comp | christmas, comp | price not recorded |  |  |  |  |
| 23 s | WRAP | WRAP | wrap | price not recorded |  |  |  |  |
| 487 s | COMP | Christmas Comp | christmas, comp | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-11 17:32:36 UTC (post 2131442035915891039)
> Learn more: https://t.co/KKUk78yR6T

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-11 17:49:41 UTC (post 2131446333949235698)
> the quantum computing threat extends far beyond Bitcoin a quantum computer capable of breaking Bitcoin's cryptography would also threaten th

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 34 s | QHOG | Quantum Hedgehog | quantum | price not recorded |  |  |  |  |
| 62 s | PUPPETS | Bitcoin Puppets | bitcoin | price not recorded |  |  |  |  |

## @MrBeast 2026-12-11 18:09:31 UTC (post 2131451326844575852)
> We really took Beast Games: World Champions to a whole new level :) I can't wait for you to see these 196 nations compete for the $5 million

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 138 s | RESTWORL | Rest World | world | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-11 19:50:31 UTC (post 2131476746411323592)
> I am *extremely bullish* on SPX6900

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-11 21:01:31 UTC (post 2131494613324120068)
> Gates pays them off for positive press https://t.co/61esJqB4Vt

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-11 22:03:47 UTC (post 2131510283676098840)
> Perps via Pumpfun have crossed $3.36B in volume just 76 days after launch, making Pumpfun the fastest Hyperliquid frontend to reach this mil

No matching launch in the next 10 minutes.

## @toly 2026-12-11 22:24:04 UTC (post 2131515388517318813)
> Let’s grow the pie for everyone https://t.co/Z09jSaRbq0

No matching launch in the next 10 minutes.

## @toly 2026-12-11 22:31:34 UTC (post 2131517276004422081)
> GPT Astra, can you find bugs in percolator? Find a bug claim the bounty, or find something that breaks common user product expectations, sub

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 48 s | ASTRA | GPT-6.3 Astra | astra | price not recorded |  |  |  |  |

## @toly 2026-12-11 22:45:03 UTC (post 2131520665677332984)
> We are gonna need to import the most vanilla researchers from Switzerland https://t.co/Osp0rCHvEL

No matching launch in the next 10 minutes.

## @toly 2026-12-11 23:09:07 UTC (post 2131526723418394671)
> I bet he hasn’t heard of a little thing I’d like to call, defAI https://t.co/n8q9LlaK8t Singularity is here. It’s not really here, but it is

No matching launch in the next 10 minutes.

## @toly 2026-12-12 00:10:34 UTC (post 2131542187875934400)
> $500 a month. Respect @sama

No matching launch in the next 10 minutes.

## @toly 2026-12-12 00:15:56 UTC (post 2131543540991975734)
> You as a developer can add a hard rule to protocol development. Assume code is frozen, no upgrade authority * assume deployment is frozen, f

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| PROMPT | rule | +0%, no liq @1.9m | -29%, no liq @5.2m | -43%, no liq @15.0m | -43%, no liq @60.7m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 79 s | PROMPT | One Prompt to rule them all | rule | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-12 01:23:58 UTC (post 2131560662111539612)
> love from @BitTorrent https://t.co/RUwUhmHSs0

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 131 s | L | love | love | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-12 01:33:44 UTC (post 2131563119998861635)
> .@BitTorrent is the new Hugging Face of AI https://t.co/Rw0F7x9nrP

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-12 01:37:49 UTC (post 2131564147037114842)
> Starlink Mini 2 gives you incredible Internet anywhere, powered by its built-in battery! https://t.co/LsBVmL9nMt

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| MINI | mini, starlink | +0%, no liq @1.7m | -1%, no liq @6.0m | -1%, no liq @15.8m | +1%, no liq @60.4m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 13 s | MINI | Starlink Mini 2 | mini, starlink | price not recorded |  |  |  |  |

## @MrBeast 2026-12-12 02:33:55 UTC (post 2131578265605468279)
> Every year we build a city for the Beast Games contestants to live in while competing for $5,000,000! 5 days until the new season 🥰 https://

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| BEAST | beast | +0%, no liq @1.2m | +0%, no liq @5.5m | -5%, no liq @15.3m | -5%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 136 s | BEAST | BEASTTOWN | beast | price not recorded |  |  |  |  |

## @elonmusk 2026-12-12 02:53:20 UTC (post 2131583150673322473)
> Boring Company adds two more stations in Vegas! https://t.co/KFtIoNlxTi

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| STATIONS | adds, stations | +0%, no liq @1.3m | +0%, no liq @5.7m | +0%, no liq @15.4m | +0%, no liq @60.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 71 s | STATIONS | Adds Stations | adds, stations | price not recorded |  |  |  |  |

## @elonmusk 2026-12-12 03:12:09 UTC (post 2131587883739861226)
> Starlink is awesome https://t.co/iqpWT53Jgp

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-12 03:22:36 UTC (post 2131590515191918823)
> banger https://t.co/WIlSFT58o1

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-12 04:02:06 UTC (post 2131600455297892381)
> How to find out which airlines have Starlink https://t.co/v2aHbpv3Wf

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| AISTARLINK | starlink | +0%, no liq @1.9m | -1%, no liq @5.2m | -1%, no liq @16.1m | -1%, no liq @60.6m | – | no |
| AIRLINES | airlines, find | +0%, no liq @1.4m | +0%, no liq @5.7m | +0%, no liq @15.5m | +0%, no liq @60.0m | – | no |
| AIRLINK | starlink | +0%, no liq @2.0m | -3%, no liq @5.3m | -3%, no liq @15.1m | -3%, no liq @60.7m | – | no |
| SF | starlink | +0%, no liq @1.5m | +0%, no liq @5.8m | +0%, no liq @15.7m | +0%, no liq @60.2m | – | no |
| STARLINKFINDR | starlink | +0%, no liq @1.9m | +86%, no liq @5.2m | -23%, no liq @15.0m | -29%, no liq @60.6m | – | no |
| SF | starlink | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @16.1m | +0%, no liq @60.6m | – | no |
| SF | starlink | +0%, no liq @1.5m | +0%, no liq @5.8m | +0%, no liq @15.6m | +0%, no liq @60.1m | – | no |
| STARLINKFINDR | starlink | +0%, no liq @1.6m | -2%, no liq @6.0m | -2%, no liq @15.7m | -2%, no liq @60.2m | – | no |
| SI | starlink | missed | missed | missed | missed | – | no |
| STARLINKFINDR | starlink | +0%, no liq @1.8m | +0%, no liq @5.1m | +0%, no liq @15.9m | -3%, no liq @60.5m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 84 s | AISTARLINK | AI starlink plane | starlink | price not recorded |  |  |  |  |
| 117 s | AIRLINES | Find Airlines | airlines, find | price not recorded |  |  |  |  |
| 143 s | AIRLINK | Ai Starlink Plane | starlink | +3% | -1% | -1% | -1% | +4% (22 s) |
| 173 s | SF | Starlink Finder | starlink | price not recorded |  |  |  |  |
| 212 s | STARLINKFINDR | Starlink Finder | starlink | +3% | +109% | -12% | -18% | +188% (499 s) |
| 278 s | SF | Starlink Finder | starlink | price not recorded |  |  |  |  |
| 306 s | SF | Starlink Finder | starlink | price not recorded |  |  |  |  |
| 431 s | STARLINKFINDR | Starlink Finder | starlink | -28% | -29% | -29% | -29% | +20% (0 s) |
| 438 s | SI | Starlink Inu | starlink | price not recorded |  |  |  |  |
| 482 s | STARLINKFINDR | Starlink Finder | starlink | +3% | +3% | +3% | +0% | +69% (23 s) |

## @elonmusk 2026-12-12 04:03:15 UTC (post 2131600744344404187)
> True https://t.co/73Rm7nGEwt

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-12 04:30:35 UTC (post 2131607624328364420)
> Random good news unrelated to things I normally poast about https://t.co/YrS0IxW1gT

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-12 06:00:02 UTC (post 2131630133911921035)
> USDT across TRON, with @zerolore and @tenet_network. 🔻 https://t.co/VmWXooD4KS

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-12 06:49:31 UTC (post 2131642587962646899)
> One thing that, unironically, deeply disappoints me about these newly wealthy tech people building doomsday bunkers is that none of the bunk

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-12 07:07:42 UTC (post 2131647161796616313)
> quantum and AI-safe privacy https://t.co/Xl0czG19mX

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| QC | quantum | +0%, no liq @1.2m | -12%, no liq @5.6m | -12%, no liq @15.4m | -12%, no liq @61.1m | – | no |
| QRCOIN | quantum | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @16.1m | -0%, no liq @60.7m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 417 s | QC | Quantum Cord | quantum | -16% | -26% | -26% | -26% | +3% (1 s) |
| 441 s | QRCOIN | Quantum Resistant Coin | quantum | price not recorded |  |  |  |  |

## @VitalikButerin 2026-12-12 08:12:58 UTC (post 2131663586212606177)
> One reason why these mandatory backdoor proposals are an even more awful idea now than before is that we're currently going through a cybers

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| CA | apocalypse, cybersecurity | +0%, no liq @1.4m | +0%, no liq @5.8m | -1%, no liq @15.6m | -1%, no liq @60.3m | – | no |
| CA | apocalypse, cybersecurity | +0%, no liq @1.0m | -0%, no liq @5.4m | -0%, no liq @15.2m | -0%, no liq @61.0m | – | no |
| COLLECTION | collection, data, period | +0%, no liq @1.1m | -0%, no liq @5.4m | -0%, no liq @15.2m | -0%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 78 s | CA | Cybersecurity Apocalypse | apocalypse, cybersecurity | -30% | -30% | -30% | -30% | +0% (5 s) |
| 169 s | CA | Cybersecurity Apocalypse | apocalypse, cybersecurity | -1% | -1% | -1% | -1% | +98% (1 s) |
| 429 s | COLLECTION | Data Collection Period | collection, data, period | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-12 10:38:24 UTC (post 2131700189425766689)
> https://t.co/Id9VsXTy4C 也上 6.3 了，希望这把能开出来金色传说 https://t.co/YjaFcthyGv

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-12 10:48:49 UTC (post 2131702808663429594)
> Only Invest in things that are worth HODL-ing for years. Don’t trade this stuff. You will end up missing the biggest moves and will end up o

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-12 10:50:44 UTC (post 2131703291218415725)
> If you use Ledger, update your firmware and apps. https://t.co/ISW8pWruAJ

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| FIRMWARE | apps, firmware, update | +0%, no liq @1.6m | +0%, no liq @5.9m | +0%, no liq @15.7m | +0%, no liq @60.3m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 10 s | FIRMWARE | Update Firmware Apps | apps, firmware, update | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-12 13:15:41 UTC (post 2131739769575227743)
> The coins that will do best are the ones that inspire you to persist for reasons beyond your personal enrichment.

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-12 13:21:13 UTC (post 2131741160272277587)
> Saw a few mentions of Ray Youssef's tweet, the quoted post 👇 sums it up. A few points to add: I never committed to donating to Ray Youssef’s

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 377 s | HISTEAMRAY | His Team Ray | team | price not recorded |  |  |  |  |

## @cz_binance 2026-12-12 13:22:37 UTC (post 2131741513059328018)
> 👇 https://t.co/SkiSYGNjKK

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-12 13:34:17 UTC (post 2131744452238794837)
> Smart man! https://t.co/vfMxBPytOi

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| SMARTMAN | smart | +0%, no liq @2.4m | +0%, no liq @5.7m | +0%, no liq @15.5m | +0%, no liq @60.3m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 12 s | SMARTMAN | Smart Man | smart | price not recorded |  |  |  |  |

## @cz_binance 2026-12-12 13:37:38 UTC (post 2131745293591040186)
> We want to see more of these. https://t.co/LoFVqnlG8V

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-12 15:17:20 UTC (post 2131770381744717977)
> My view on the future of Crypto: Purely symbolic community belief movements without any unnecessary technical utility are the future of cryp

No matching launch in the next 10 minutes.

