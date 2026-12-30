# X posts and the pump.fun launches after them

Measurement only (screener/xposts_report.py), written 2026-12-30 22:34 UTC, the last 7 days. For each post, the new launches in the 10 minutes after it whose name or symbol matches a word of the post. Price moves are from the first recorded price (5 s after the launch) and exist only for the launches the launch recorder followed (qualified launches and a 2% sample); a match is not a cause.

265 post(s), 355 matching launch(es).

## Ticker mentions

Recording only (screener/xmentions.py), the last 7 days. Cashtags, Solana and EVM addresses in the saved posts (at most 5 a post), each looked up once on DexScreener (only a pair that is traded; "no traded pair" when none is), $BTC, $ETH and $SOL from the Binance minute log. Changes are from the price at the first check (not the post's own time); BTC is over the same real times, from the once-a-minute price log. "large": BTC, ETH, SOL, BNB, XRP, DOGE or above $5 billion. A handful of mentions says nothing yet; a mention is not a cause.

14 mention(s) in 12 post(s): 8 identified, 6 no traded pair.

| Account | Coins | Mentions | 5m coin avg / median (n) | 5m BTC avg / median | 15m coin avg / median (n) | 15m BTC avg / median | 60m coin avg / median (n) | 60m BTC avg / median |
|---|---|---|---|---|---|---|---|---|
| @blknoiz06 | large | 2 | +0.04% / +0.04% (2) | +0.04% / +0.04% | +0.02% / +0.02% (2) | +0.02% / +0.02% | +0.07% / +0.07% (2) | +0.07% / +0.07% |
| @blknoiz06 | small | 3 | +0.00% / +0.00% (3) | +0.02% / +0.01% | -0.02% / -0.00% (3) | +0.10% / +0.11% | +0.00% / +0.00% (3) | -0.32% / -0.08% |
| @justinsuntron | small | 2 | +0.00% / +0.00% (2) | -0.16% / -0.16% | +0.00% / +0.00% (2) | -0.06% / -0.06% | +0.00% / +0.00% (2) | +0.08% / +0.08% |
| @saylor | small | 1 | +0.00% / +0.00% (1) | +0.06% / +0.06% | +0.05% / +0.05% (1) | -0.01% / -0.01% | +0.48% / +0.48% (1) | +0.57% / +0.57% |

Latest mentions (newest first; candidates = different tokens with that symbol in DexScreener's search answer, so more than 1 means the ticker is ambiguous):

| Posted (UTC) | Account | Mention | Coin | Candidates | Large | First check after | 1 h change at first check | 5m | 15m | 60m | 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-30 21:15 | @saylor | $STRC | no traded pair | 2 | – | – | – | – | – | – | – |
| 2026-12-30 06:43 | @blknoiz06 | $ZEC | ZEC (bsc) | 22 | no | 0.5 min | -0.3% | +0.1% | +0.0% | +1.3% | – |
| 2026-12-30 06:43 | @blknoiz06 | $BTC | BTC (binance) | 1 | yes | 0.5 min | -0.1% | +0.2% | +0.1% | +0.1% | – |
| 2026-12-29 07:11 | @blknoiz06 | $PUMP | PUMP (solana) | 10 | no | 2.3 min | -0.6% | -0.1% | -0.1% | -1.2% | -1.4% |
| 2026-12-28 23:07 | @saylor | $STRC | no traded pair | 4 | – | – | – | – | – | – | – |
| 2026-12-28 18:32 | @saylor | $STRC | no traded pair | 4 | – | – | – | – | – | – | – |
| 2026-12-28 14:41 | @saylor | $STRC | no traded pair | 3 | – | – | – | – | – | – | – |
| 2026-12-28 13:03 | @saylor | $STRC | no traded pair | 2 | – | – | – | – | – | – | – |
| 2026-12-28 13:03 | @saylor | $MSTR | MSTR (robinhood) | 12 | no | 0.8 min | +0.3% | +0.0% | +0.0% | +0.5% | +0.2% |
| 2026-12-28 04:54 | @blknoiz06 | $BTC | BTC (binance) | 1 | yes | 1.5 min | -0.4% | -0.1% | -0.1% | +0.0% | +1.8% |
| 2026-12-27 18:03 | @blknoiz06 | $ANT | ANT (solana) | 8 | no | 0.2 min | +0.0% | +0.0% | -0.0% | +0.0% | -1.7% |
| 2026-12-24 22:05 | @justinsuntron | $TRON | no traded pair | 5 | – | – | – | – | – | – | – |
| 2026-12-24 06:45 | @justinsuntron | $TRON | TRON (solana) | 3 | no | 0.7 min | – | +0.0% | +0.0% | +0.0% | +0.0% |
| 2026-12-23 16:58 | @justinsuntron | $TRON | TRON (solana) | 2 | no | 1.4 min | – | +0.0% | +0.0% | +0.0% | +0.0% |

## Posts seen late

The last 7 days: per account, the posts saved more than 3 minutes after they were posted, and why; and the rounds (one every 120 s) it was not asked, and why. An account skipped for the per-account limit starts again from that moment the next day: the posts it made meanwhile are not read at all, so they are not in the late count. 'not recorded': saved before the reasons were recorded (2026-11-20).

| Account | Posts saved | Seen late | Why late | Rounds not asked (why) |
|---|---|---|---|---|
| @a1lon9 | 16 | 0 | – | 1: 1 X error or pause |
| @blknoiz06 | 35 | 3 | 3 other | 773: 772 per-account limit, 1 X error or pause |
| @cz_binance | 8 | 0 | – | 1: 1 X error or pause |
| @elonmusk | 48 | 28 | 28 other | 4156: 4156 per-account limit |
| @justinsuntron | 35 | 5 | 5 other | 1788: 1787 per-account limit, 1 X error or pause |
| @mrbeast | 5 | 0 | – | – |
| @muststopmurad | 25 | 0 | – | – |
| @pumpfun | 21 | 0 | – | – |
| @saylor | 18 | 0 | – | – |
| @toly | 45 | 22 | 22 other | 3421: 3421 per-account limit |
| @vitalikbuterin | 13 | 0 | – | 191: 191 per-account limit |

## Posts and the launches after them

## @toly 2026-12-23 00:15:51 UTC (post 2135529783920636375)
> TowerBFT remains an unsolved millennium prize https://t.co/19d9EA5Htq

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| TowerBFT | towerbft | +0%, no liq @2.0m | +0%, no liq @5.2m | -3%, no liq @15.3m | -9%, no liq @60.2m | – | no |
| TowerBFT | towerbft | +0%, no liq @1.6m | -17%, no liq @5.9m | -17%, no liq @16.0m | -17%, no liq @61.0m | – | no |
| TowerBFT | towerbft | +0%, no liq @1.3m | -0%, no liq @5.7m | -0%, no liq @15.7m | -2%, no liq @60.7m | – | no |
| TowerBFT | towerbft | +0%, no liq @1.7m | +102%, liq $12,395 @6.1m | -94%, liq $1,216 @15.0m | -95%, liq $1,166 @60.0m | $14,556 | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 10 s | TowerBFT | TowerBFT | towerbft | price not recorded |  |  |  |  |
| 35 s | TowerBFT | TowerBFT | towerbft | price not recorded |  |  |  |  |
| 50 s | TowerBFT | TowerBFT | towerbft | price not recorded |  |  |  |  |
| 91 s | TowerBFT | TowerBFT | towerbft | price not recorded |  |  |  |  |

## @toly 2026-12-23 00:19:50 UTC (post 2135530787672031403)
> Quantum glow up https://t.co/7zSogZyZVw

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| QGU | glow, quantum | +0%, no liq @1.9m | -0%, no liq @5.3m | -26%, no liq @15.3m | -26%, no liq @60.2m | – | no |
| QGU | glow, quantum | +0%, no liq @1.9m | +3%, no liq @5.4m | -20%, no liq @15.2m | -23%, no liq @60.2m | – | no |
| QGU | glow, quantum | +0%, no liq @1.0m | -6%, no liq @5.6m | -10%, no liq @15.4m | -10%, no liq @60.4m | – | no |
| QGU | glow, quantum | +0%, no liq @1.6m | -0%, no liq @5.2m | -17%, no liq @16.0m | -18%, no liq @61.0m | – | no |
| QGU | glow, quantum | +0%, no liq @1.5m | +0%, no liq @5.0m | +0%, no liq @15.9m | -1%, no liq @60.9m | – | no |
| QGU | glow, quantum | +0%, no liq @1.1m | +0%, no liq @5.7m | +0%, no liq @15.5m | +0%, no liq @60.5m | – | no |
| QGU | glow, quantum | +0%, no liq @2.0m | -74%, no liq @5.5m | -74%, no liq @15.2m | -74%, no liq @60.2m | – | no |
| QGU | glow, quantum | +0%, no liq @1.9m | +0%, no liq @5.3m | -0%, no liq @15.1m | -16%, no liq @60.1m | – | no |
| QGU | glow, quantum | +0%, no liq @2.3m | -80%, no liq @5.6m | -80%, no liq @15.4m | -86%, no liq @60.4m | – | no |
| QGU | glow, quantum | +0%, no liq @2.1m | +0%, no liq @5.4m | +0%, no liq @15.2m | +0%, no liq @60.2m | – | no |
| QGU | glow, quantum | +0%, no liq @1.9m | +0%, no liq @5.2m | -1%, no liq @15.0m | -1%, no liq @60.0m | – | no |
| PQZ | quantum | +0%, no liq @1.5m | -2%, no liq @5.8m | -2%, no liq @15.7m | -2%, no liq @60.6m | – | no |
| QGU | glow, quantum | +0%, no liq @1.2m | +0%, no liq @5.5m | -0%, no liq @15.4m | -0%, no liq @60.4m | – | no |
| QGU | glow, quantum | +0%, no liq @2.0m | -2%, no liq @5.3m | -2%, no liq @15.2m | -2%, no liq @60.1m | – | no |
| QGU | glow, quantum | +0%, no liq @1.8m | -78%, no liq @5.1m | -79%, no liq @16.1m | -79%, no liq @61.0m | – | no |
| PQZ | quantum | +0%, no liq @1.8m | +0%, no liq @5.0m | -2%, no liq @16.0m | -4%, no liq @61.0m | – | no |
| QGU | glow, quantum | +0%, no liq @1.6m | -2%, no liq @5.9m | -3%, no liq @15.8m | -3%, no liq @60.8m | – | no |
| QGU | glow, quantum | +0%, no liq @1.8m | -71%, no liq @5.0m | -71%, no liq @16.0m | -71%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 35 s | QGU | Quantum Glow Up | glow, quantum | price not recorded |  |  |  |  |
| 104 s | QGU | Quantum Glow Up | glow, quantum | price not recorded |  |  |  |  |
| 157 s | QGU | Quantum Glow Up | glow, quantum | price not recorded |  |  |  |  |
| 184 s | QGU | Quantum Glow Up | glow, quantum | price not recorded |  |  |  |  |
| 191 s | QGU | Quantum Glow Up | glow, quantum | price not recorded |  |  |  |  |
| 216 s | QGU | Quantum Glow Up | glow, quantum | price not recorded |  |  |  |  |
| 232 s | QGU | Quantum Glow Up | glow, quantum | price not recorded |  |  |  |  |
| 240 s | QGU | Quantum Glow Up | glow, quantum | price not recorded |  |  |  |  |
| 290 s | QGU | Quantum Glow Up | glow, quantum | price not recorded |  |  |  |  |
| 299 s | QGU | Quantum Glow Up | glow, quantum | price not recorded |  |  |  |  |
| 314 s | QGU | Quantum Glow Up | glow, quantum | price not recorded |  |  |  |  |
| 340 s | PQZ | Post Quantum Zebra | quantum | price not recorded |  |  |  |  |
| 357 s | QGU | Quantum Glow Up | glow, quantum | price not recorded |  |  |  |  |
| 372 s | QGU | Quantum Glow Up | glow, quantum | price not recorded |  |  |  |  |
| 383 s | QGU | Quantum Glow Up | glow, quantum | price not recorded |  |  |  |  |
| 388 s | PQZ | Post Quantum Zebra | quantum | price not recorded |  |  |  |  |
| 465 s | QGU | Quantum Glow Up | glow, quantum | price not recorded |  |  |  |  |
| 518 s | QGU | Quantum Glow Up | glow, quantum | price not recorded |  |  |  |  |

## @elonmusk 2026-12-23 01:34:20 UTC (post 2135549533555662937)
> 2027 will be super weird https://t.co/kLNZnYLrOG

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| AWY | weird | +0%, no liq @1.9m | +0%, no liq @5.1m | -0%, no liq @15.6m | -0%, no liq @60.9m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 121 s | AWY | a weird year | weird | price not recorded |  |  |  |  |

## @elonmusk 2026-12-23 02:24:08 UTC (post 2135562065960137127)
> Doesn’t sound like the humans are fully in control https://t.co/XzO3RC9T7f

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-23 02:40:39 UTC (post 2135566225954738378)
> The focus has always been on real-world utility and building infrastructure that people use every day. 🔻 https://t.co/2yckTbQ4yt

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-23 03:43:42 UTC (post 2135582093514293688)
> Now this. 🤷 https://t.co/qxxw1Cx1Qo

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-23 05:00:02 UTC (post 2135601299752472735)
> Excited to see where everyday adoption takes us in 2027. https://t.co/TFXTAmC1Ac

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-23 09:00:02 UTC (post 2135661701152571782)
> USDD PSM on @Uniswap. https://t.co/fE7OkIYQzP

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-23 09:20:02 UTC (post 2135666730739683797)
> 过年拼手速 https://t.co/D9vo4LL5Uk

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-23 12:22:24 UTC (post 2135712624826515811)
> some resources i'd recommend for anyone looking to get better at technical analysis - Technical Analysis of the Financial Markets by John J.

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| BEETCOIN | beetcoin | +0%, no liq @1.7m | +3%, no liq @5.2m | -9%, no liq @15.0m | -9%, no liq @60.1m | – | no |
| Beetcoin | beetcoin | +0%, no liq @1.6m | +0%, no liq @5.2m | -1%, no liq @16.1m | -5%, no liq @60.1m | – | no |
| BEETCOIN | beetcoin | +0%, no liq @1.0m | -17%, no liq @5.6m | -17%, no liq @15.4m | -17%, no liq @60.5m | – | no |
| BEETCOIN | beetcoin | missed | missed | missed | missed | – | no |
| BEETCOIN | beetcoin | +0%, no liq @1.7m | +0%, no liq @5.1m | +0%, no liq @16.1m | +0%, no liq @60.0m | – | no |
| BETC | beetcoin | +0%, no liq @1.3m | +0%, no liq @5.8m | +0%, no liq @15.6m | +0%, no liq @60.6m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 21 s | BEETCOIN | Beetcoin | beetcoin | price not recorded |  |  |  |  |
| 23 s | Beetcoin | Beetcoin | beetcoin | price not recorded |  |  |  |  |
| 62 s | BEETCOIN | Beetcoin | beetcoin | price not recorded |  |  |  |  |
| 66 s | BEETCOIN | Beetcoin | beetcoin | price not recorded |  |  |  |  |
| 92 s | BEETCOIN | Beetcoin | beetcoin | price not recorded |  |  |  |  |
| 120 s | BETC | BEETCOIN | beetcoin | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-23 13:10:58 UTC (post 2135724849519644903)
> In Crypto, you are not investing in coins, memes or tech. You are investing in People. Which coin is attracting the most high-integrity, lon

No matching launch in the next 10 minutes.

## @MrBeast 2026-12-23 13:59:00 UTC (post 2135736936362803329)
> USAIN BOLT IS ON BEAST GAMES ⚡️ Episode 4 and 5 are out now on Prime Video :D https://t.co/daD7PiZwkK

No matching launch in the next 10 minutes.

## @saylor 2026-12-23 14:19:54 UTC (post 2135742196552990724)
> It was a hard year to own credit. Five of these seven widely traded ETFs lost money, even after counting dividends. Stretch ($STRC) led them

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 109 s | MONEY | Hyper Money | money | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-23 15:12:43 UTC (post 2135755490001125876)
> four horsemen! https://t.co/IU5AmVHGeY

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-23 15:14:00 UTC (post 2135755810613383275)
> i really think ppl are underappreciating spcx's position in the market atm

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| SPCX | spcx | +0%, no liq @1.2m | +0%, no liq @5.6m | -1%, no liq @15.6m | -1%, no liq @60.7m | – | no |
| SPCX | spcx | +0%, no liq @2.0m | -81%, no liq @5.2m | -81%, no liq @15.2m | -81%, no liq @60.4m | – | no |
| SPCX | spcx | +0%, no liq @1.6m | +0%, no liq @6.1m | +0%, no liq @15.9m | +0%, no liq @60.0m | – | no |
| SPCX | spcx | missed | missed | missed | missed | – | no |
| spcx | spcx | +0%, no liq @1.3m | -71%, no liq @5.8m | -71%, no liq @15.6m | -71%, no liq @60.8m | – | no |
| spcx | spcx | +0%, no liq @1.4m | -75%, no liq @5.8m | -75%, no liq @15.7m | -75%, no liq @60.9m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 73 s | SPCX | SPCXCOIN | spcx | price not recorded |  |  |  |  |
| 95 s | SPCX | SPCXCOIN | spcx | price not recorded |  |  |  |  |
| 316 s | SPCX | SPCXCOIN | spcx | price not recorded |  |  |  |  |
| 450 s | SPCX | SPCXCOIN | spcx | price not recorded |  |  |  |  |
| 466 s | spcx | SPCXCOIN | spcx | price not recorded |  |  |  |  |
| 526 s | spcx | SPCXCOIN | spcx | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-23 15:30:00 UTC (post 2135759838202470474)
> The numbers tell the story. See you in 2027. https://t.co/LZGBojML3K

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-23 16:24:11 UTC (post 2135773473016602756)
> 24 hours to go in the $1,000,000 Christmas Comp 🎄🏆 The race for the grand prize of $300K is closer than ever! It currently takes just under 

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| COMP | christmas, comp | +0%, no liq @2.7m | +0%, no liq @6.1m | +0%, no liq @15.9m | +0%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 1 s | COMP | Christmas Comp | christmas, comp | price not recorded |  |  |  |  |
| 170 s | XMASTREE | Christmas Tree | christmas | price not recorded |  |  |  |  |
| 185 s | CHRISTMAS | Christmas | christmas | price not recorded |  |  |  |  |

## @toly 2026-12-23 16:25:18 UTC (post 2135773756622864623)
> 👑👑👑 https://t.co/SUM8EPDAS0

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-23 16:25:42 UTC (post 2135773853418680714)
> over 80,000 users have signed up for the $1M Christmas Comp! but only the top 30 traders will take home prizes ranging from $10K to $300K ex

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| XMASTREE | christmas | +0%, no liq @1.0m | +0%, no liq @5.5m | +0%, no liq @15.3m | -58%, no liq @60.4m | – | no |
| CHRISTMAS | christmas | +0%, no liq @1.9m | +0%, no liq @5.2m | -3%, no liq @15.1m | -3%, no liq @60.2m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 79 s | XMASTREE | Christmas Tree | christmas | price not recorded |  |  |  |  |
| 94 s | CHRISTMAS | Christmas | christmas | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-23 16:58:44 UTC (post 2135782167720739210)
> $TRON is finally on TRON blockchain! Few understand. https://t.co/ldcUxy1GiN

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-23 17:21:20 UTC (post 2135787856966848732)
> Delusional Bulls Will Win in the End.

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| DBWW | bulls, delusional | +0%, no liq @1.9m | -69%, no liq @5.2m | -69%, no liq @15.1m | -69%, no liq @60.0m | – | no |
| DBWW | bulls, delusional | +0%, no liq @1.1m | -58%, no liq @5.5m | -58%, no liq @15.3m | -58%, no liq @60.4m | – | no |
| DBWW | bulls, delusional | +0%, no liq @1.6m | +0%, no liq @5.9m | +0%, no liq @15.8m | +0%, no liq @60.8m | – | no |
| DBWW | bulls, delusional | +0%, no liq @1.1m | -1%, no liq @5.4m | -2%, no liq @15.2m | -2%, no liq @60.3m | – | no |
| DBWW | bulls, delusional | +0%, no liq @1.6m | -1%, no liq @6.0m | -1%, no liq @15.8m | -1%, no liq @60.9m | – | no |
| DBWW | bulls, delusional | +0%, no liq @1.4m | +0%, no liq @5.8m | +0%, no liq @15.7m | +0%, no liq @60.7m | – | no |
| DBWW | bulls, delusional | +0%, no liq @1.6m | +0%, no liq @6.0m | +0%, no liq @15.8m | +0%, no liq @60.9m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 55 s | DBWW | Delusional Bulls Will Win | bulls, delusional | price not recorded |  |  |  |  |
| 167 s | DBWW | Delusional Bulls Will Win | bulls, delusional | price not recorded |  |  |  |  |
| 274 s | DBWW | Delusional Bulls Will Win | bulls, delusional | price not recorded |  |  |  |  |
| 304 s | DBWW | Delusional Bulls Will Win | bulls, delusional | price not recorded |  |  |  |  |
| 399 s | DBWW | Delusional Bulls Will Win | bulls, delusional | price not recorded |  |  |  |  |
| 545 s | DBWW | Delusional Bulls Will Win | bulls, delusional | price not recorded |  |  |  |  |
| 598 s | DBWW | Delusional Bulls Will Win | bulls, delusional | price not recorded |  |  |  |  |

## @saylor 2026-12-23 17:23:38 UTC (post 2135788432920117507)
> Going up, Laura. https://t.co/higu1ONDIp

No matching launch in the next 10 minutes.

## @saylor 2026-12-23 17:23:38 UTC (post 2135788434447093980)
> Credit to @AlexesNakamoto for the original video. The Bitcoin legal department insisted on the final line.

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-23 17:46:43 UTC (post 2135794243004502515)
> Made by humans before digital super intelligence https://t.co/K0JbBDe8U7

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 9 s | DSI | Digital Super Inu | digital, super | price not recorded |  |  |  |  |
| 11 s | DSI | digital super intelligence | digital, intelligence, super | price not recorded |  |  |  |  |
| 41 s | HUMANS | Made by humans | humans, made | price not recorded |  |  |  |  |
| 58 s | DSI | Digital Super Inu | digital, super | price not recorded |  |  |  |  |
| 84 s | Mbh | MADE BY HUMANS | humans, made | price not recorded |  |  |  |  |
| 90 s | DSI | Digital Super Inu | digital, super | price not recorded |  |  |  |  |
| 106 s | DSI | Digital Super Inu | digital, super | price not recorded |  |  |  |  |
| 121 s | SUPERCAP | Super Capybara | super | price not recorded |  |  |  |  |
| 136 s | DSI | Digital Super Inu | digital, super | price not recorded |  |  |  |  |
| 147 s | HUMANS | BONDED YESTERDAY | humans | price not recorded |  |  |  |  |
| 160 s | HUMANS | Made by humans | humans, made | price not recorded |  |  |  |  |
| 235 s | ROBOT | Super Robot | super | price not recorded |  |  |  |  |
| 246 s | $DSI | digitial super inu | super | price not recorded |  |  |  |  |
| 359 s | DSI | Digital Super Inu | digital, super | price not recorded |  |  |  |  |
| 379 s | DSI | Digital Super Inu | digital, super | price not recorded |  |  |  |  |
| 457 s | DSI | Digital Super Inu | digital, super | price not recorded |  |  |  |  |
| 487 s | DSI | Digital Super Inu | digital, super | price not recorded |  |  |  |  |
| 508 s | DSI | Digital Super Inu | digital, super | price not recorded |  |  |  |  |
| 510 s | DSI | Digital Super Inu | digital, super | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-23 18:18:02 UTC (post 2135802123954577713)
> Jake Paul vs. Cédric Doumbé Tomorrow. Place a prediction on the fight via the Pumpfun app to be eligible for your share of $250K in Callout 

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| PAUL | paul | +0%, no liq @2.8m | +0%, no liq @5.0m | +0%, no liq @16.0m | +0%, no liq @60.0m | – | no |
| PAUL | jake, paul | +0%, no liq @2.6m | +0%, no liq @6.0m | +1%, no liq @15.9m | +1%, no liq @61.0m | – | no |
| PAUL | paul | +0%, no liq @1.8m | +0%, no liq @5.1m | +0%, no liq @15.0m | +1%, no liq @60.1m | – | no |
| RUKNKJAKE | jake | +0%, no liq @1.8m | -0%, no liq @5.1m | -0%, no liq @16.1m | -0%, no liq @60.1m | – | no |
| PAUL | paul | +0%, no liq @1.5m | +0%, no liq @5.9m | +0%, no liq @15.8m | +0%, no liq @61.0m | – | no |
| PAUL | paul | +0%, no liq @2.1m | -0%, no liq @5.3m | -1%, no liq @15.2m | -1%, no liq @60.4m | – | no |
| PANDORA | prediction, pumpfun | +0%, no liq @1.5m | +0%, no liq @5.9m | +0%, no liq @15.8m | -2%, no liq @60.9m | – | no |
| PANDORA | prediction, pumpfun | +0%, no liq @1.7m | -2%, no liq @5.0m | -2%, no liq @16.0m | -2%, no liq @60.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 22 s | PAUL | Paul | paul | price not recorded |  |  |  |  |
| 28 s | PAUL | Team Jake Paul | jake, paul | price not recorded |  |  |  |  |
| 147 s | PAUL | Paul | paul | price not recorded |  |  |  |  |
| 150 s | RUKNKJAKE | Ruknk Jake | jake | price not recorded |  |  |  |  |
| 164 s | PAUL | Paul | paul | price not recorded |  |  |  |  |
| 199 s | PAUL | Paul | paul | price not recorded |  |  |  |  |
| 298 s | PANDORA | Pumpfun prediction | prediction, pumpfun | price not recorded |  |  |  |  |
| 353 s | PANDORA | Pumpfun prediction | prediction, pumpfun | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-23 18:18:03 UTC (post 2135802128014696859)
> Learn more: https://t.co/l9nMu3LTKL

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-23 18:18:05 UTC (post 2135802136080584765)
> https://t.co/9hJNdVecan

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-23 18:24:43 UTC (post 2135803807775023415)
> most consistent biz in crypto https://t.co/OShy94Q6Cq

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-23 18:30:49 UTC (post 2135805341401329983)
> Just three Starship early production flights, carrying about half standard load, exceeded payload to orbit of all other rockets, apart from 

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-23 18:39:47 UTC (post 2135807600482742397)
> Be sure to claim accounts for your kids! https://t.co/rGRHm372LK

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 19 s | TA | Trump Accounts | accounts | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-23 19:01:12 UTC (post 2135812989794033752)
> very good https://t.co/j7aNgu2vsO

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-23 19:11:31 UTC (post 2135815583505760339)
> very wild that we are living through this in real time https://t.co/bEP0d3Kqxl

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| ROCKET | wild | +0%, no liq @1.9m | -0%, no liq @5.2m | -0%, no liq @15.1m | -0%, no liq @60.5m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 36 s | ROCKET | Wild Rocket | wild | -97% | -97% | -97% | -97% | +25% (0 s) |

## @blknoiz06 2026-12-23 20:24:24 UTC (post 2135833925842784599)
> the information asymmetry is vast atm

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-23 20:36:17 UTC (post 2135836916419572058)
> Millions of people will join the SPX6900 community over the coming years. We will look back at these times as us correctly awaiting the inev

No matching launch in the next 10 minutes.

## @toly 2026-12-23 22:15:04 UTC (post 2135861776646541366)
> Classic https://t.co/V2dQ0vVtWq

No matching launch in the next 10 minutes.

## @toly 2026-12-24 02:41:35 UTC (post 2135928848390967439)
> Gell-Mann amnesia but for agents. AI really good at really complex things that you kind of understand, and really bad at things that are sim

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-24 03:01:06 UTC (post 2135933759795122352)
> Grok @Bot rocks https://t.co/sk0u0O4XKQ

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| GROK | grok | +0%, no liq @1.4m | -17%, no liq @6.0m | -17%, no liq @15.8m | -17%, no liq @60.5m | – | no |
| gbr | grok, rocks | +0%, no liq @1.4m | +0%, no liq @5.8m | +0%, no liq @15.7m | +0%, no liq @60.4m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 78 s | GROK | GROK BOT | grok | price not recorded |  |  |  |  |
| 215 s | gbr | Grok Bot Rocks | grok, rocks | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-24 03:28:20 UTC (post 2135940611605745758)
> https://t.co/MvZAPaFpfg

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-24 06:44:14 UTC (post 2135989913019654259)
> 每天坚持持续买入，从未卖出，坚决 https://t.co/Pj43ABCrHv

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-24 06:45:30 UTC (post 2135990231161884717)
> $TRON is now on @Poloniex #Xstocks https://t.co/qy61bq2gel

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-24 07:34:40 UTC (post 2136002606157955165)
> I’d be disappointed if solar didn’t begin volume production within 12 months https://t.co/JyoMZoTJrB

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-24 07:48:44 UTC (post 2136006143042564480)
> TRON重磅登录P网交易所！ https://t.co/PmHrflPI6r

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-24 07:50:38 UTC (post 2136006621939810703)
> Give Grok @Bot your hardest jobs https://t.co/Qmwqzyr8Hx

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| GROKBOT | grok, hardest, jobs | +0%, no liq @2.1m | +0%, no liq @5.3m | +0%, no liq @15.2m | +0%, no liq @60.5m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 53 s | GROKBOT | Grok Bot Hardest Jobs | grok, hardest, jobs | price not recorded |  |  |  |  |

## @VitalikButerin 2026-12-24 08:03:54 UTC (post 2136009962375778433)
> Remember 2013 when we considered ZKPs moon math?

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| $MFRG | moon | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.0m | +0%, no liq @60.9m | – | no |
| $MOONCAT | moon | +0%, no liq @1.7m | +0%, no liq @6.1m | +0%, no liq @15.9m | +0%, no liq @60.7m | – | no |
| $MOONCAT | moon | +0%, no liq @1.1m | +0%, no liq @5.4m | +0%, no liq @15.3m | +0%, no liq @60.0m | – | no |
| $MOONCAT | moon | +0%, no liq @2.0m | +0%, no liq @5.3m | +0%, no liq @15.2m | +0%, no liq @61.0m | – | no |
| DIWATA | moon | +0%, no liq @1.9m | +0%, no liq @5.1m | +0%, no liq @16.7m | +0%, no liq @60.8m | – | no |
| $MOONCAT | moon | +0%, no liq @1.1m | +0%, no liq @5.5m | +0%, no liq @15.9m | +0%, no liq @60.0m | – | no |
| $MOONCAT | moon | +0%, no liq @1.6m | -86%, no liq @6.0m | -86%, no liq @15.3m | -86%, no liq @60.6m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 182 s | $MFRG | 🐸 Moon Frog | moon | price not recorded |  |  |  |  |
| 259 s | $MOONCAT | MOON CAT | moon | price not recorded |  |  |  |  |
| 298 s | $MOONCAT | MOON CAT | moon | price not recorded |  |  |  |  |
| 306 s | $MOONCAT | MOON CAT | moon | price not recorded |  |  |  |  |
| 316 s | DIWATA | Moon Diwata | moon | price not recorded |  |  |  |  |
| 429 s | $MOONCAT | MOON CAT | moon | price not recorded |  |  |  |  |
| 462 s | $MOONCAT | MOON CAT | moon | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-24 09:58:20 UTC (post 2136038759250739228)
> +1M accounts in a week. https://t.co/hU2wQRzZTD

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-24 10:10:40 UTC (post 2136041864457540042)
> 火币也即将上线波场链上RWA！🫡 https://t.co/vQp9kl0DlY

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-24 10:49:58 UTC (post 2136051751610646696)
> Bitcoin https://t.co/eBb7MBHP9H

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| BITCOIN | bitcoin | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 426 s | BITCOIN | Bitcoin | bitcoin | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-24 10:52:46 UTC (post 2136052457310691806)
> 给腾讯大模型一次机会！ https://t.co/s8Y6oJeAzI

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-24 12:30:02 UTC (post 2136076935298224508)
> BitTorrent Neo on Windows. https://t.co/AXp8nkgTvF

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-24 12:54:16 UTC (post 2136083032075305436)
> Holding the right Crypto assets over the next several years will be the deciding factor between you escaping or being forever stuck in the p

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| RIGHT | right | +0%, no liq @2.0m | -20%, no liq @5.2m | -38%, no liq @15.1m | -44%, no liq @60.1m | – | no |
| RIGHT | right | +0%, no liq @1.6m | -3%, no liq @6.0m | -4%, no liq @15.8m | -4%, no liq @60.9m | – | no |
| RIGHT | right | +0%, no liq @1.4m | -4%, no liq @5.8m | +18%, no liq @15.6m | -9%, no liq @60.7m | – | no |
| RWA | assets | +0%, no liq @2.1m | -20%, no liq @5.4m | -35%, no liq @15.2m | -35%, no liq @60.2m | – | no |
| RWA | assets | +0%, no liq @2.0m | +22%, no liq @5.3m | +6%, no liq @15.1m | +6%, no liq @60.1m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 51 s | RIGHT | The Right Coin | right | price not recorded |  |  |  |  |
| 72 s | RIGHT | The Right Coin | right | price not recorded |  |  |  |  |
| 85 s | RIGHT | The Right Coin | right | price not recorded |  |  |  |  |
| 307 s | RWA | Real World Assets | assets | price not recorded |  |  |  |  |
| 313 s | RWA | Real World Assets | assets | price not recorded |  |  |  |  |

## @saylor 2026-12-24 13:57:53 UTC (post 2136099041830445493)
> My prediction for 2140: The last bitcoin has been mined. The next block comes anyway. The network remains unscathed, more secure than ever, 

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| GETPAID | getting | +0%, no liq @1.4m | +0%, no liq @5.9m | +0%, no liq @15.9m | +0%, no liq @60.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 349 s | GETPAID | You guys are getting paid? | getting | price not recorded |  |  |  |  |

## @cz_binance 2026-12-24 14:24:06 UTC (post 2136105640640856334)
> Merry Christmas🌲

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| CA | christmas | +0%, no liq @1.1m | +3%, no liq @5.5m | -58%, no liq @15.4m | -57%, no liq @60.4m | – | no |
| TREE | christmas | +0%, no liq @2.0m | +0%, no liq @5.3m | +0%, no liq @15.2m | +0%, no liq @60.2m | – | no |
| DogMas | christmas | +0%, no liq @1.1m | +12%, no liq @5.5m | +12%, no liq @15.3m | +12%, no liq @60.4m | – | no |
| CHRIST31 | christmas | +0%, no liq @2.0m | +0%, no liq @5.3m | +0%, no liq @15.1m | +0%, no liq @60.2m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 330 s | CA | Christmas Asset | christmas | price not recorded |  |  |  |  |
| 407 s | TREE | Christmas tree | christmas | price not recorded |  |  |  |  |
| 465 s | DogMas | Christmas Dog | christmas | price not recorded |  |  |  |  |
| 541 s | CHRIST31 | Christmas Beer Water | christmas | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-24 17:09:52 UTC (post 2136147355959464306)
> Top-tier Memecoins will outperform Utility coins, Revenue coins and even SoV coins. Just watch.

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| TOPTIER | tier | missed | missed | missed | missed | – | no |
| S | tier | +0%, no liq @1.8m | -2%, no liq @5.0m | -4%, no liq @15.9m | -4%, no liq @60.9m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 53 s | TOPTIER | Top-tier Coin | tier | price not recorded |  |  |  |  |
| 65 s | S | S TIER COIN | tier | price not recorded |  |  |  |  |

## @toly 2026-12-24 17:34:01 UTC (post 2136153435418562829)
> I have grok connected to this. So you can talk to an AI that is about as smart as me to get the real world experience. https://t.co/1T3jSndR

No matching launch in the next 10 minutes.

## @toly 2026-12-24 18:04:49 UTC (post 2136161186618180081)
> $36 buckarooos! https://t.co/P3jR11twu8

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-24 20:24:00 UTC (post 2136196212592435531)
> THE WINNERS OF THE $1,000,000 CHRISTMAS COMP ARE IN 🎄🏆 https://t.co/Z6HNdJvFSU

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| CHRISTMAS | christmas, comp | missed | +0%, no liq @5.3m | -13%, no liq @15.2m | -13%, no liq @60.3m | – | no |
| WINNERS | winners | missed | missed | +0%, no liq @15.2m | +0%, no liq @60.3m | – | no |
| WINNERS | winners | missed | missed | missed | missed | – | no |
| COMP | christmas, comp | missed | +0%, no liq @5.3m | +0%, no liq @15.2m | +0%, no liq @60.3m | – | no |
| XCOMP | christmas, comp | +0%, no liq @2.5m | +0%, no liq @5.8m | +0%, no liq @15.7m | +0%, no liq @60.8m | – | no |
| XMASCOMP | christmas, comp | +0%, no liq @2.2m | +0%, no liq @5.5m | +0%, no liq @15.4m | +0%, no liq @60.5m | – | no |
| PEPEMAS | christmas | +0%, no liq @1.9m | +62%, liq $9,994 @5.2m | +165%, liq $13,084 @15.1m | -94%, liq $1,148 @60.1m | $14,730 | no |
| christcam | christmas | +0%, no liq @1.4m | +0%, no liq @5.8m | +0%, no liq @15.7m | +0%, no liq @60.8m | – | no |
| Miracle | christmas | +0%, no liq @1.0m | +3%, no liq @5.5m | +3%, no liq @15.3m | +3%, no liq @60.4m | – | no |
| PEPEMAS | christmas | +0%, no liq @2.4m | -64%, no liq @5.7m | -64%, no liq @15.5m | -64%, no liq @60.6m | – | no |
| PEPEMAS | christmas | +0%, no liq @2.2m | -64%, no liq @5.5m | -64%, no liq @15.4m | -64%, no liq @60.5m | – | no |
| PEPEMAS | christmas | +0%, no liq @2.0m | -64%, no liq @5.4m | -64%, no liq @15.2m | -64%, no liq @60.3m | – | no |
| PEPEMAS | christmas | +0%, no liq @1.4m | -64%, no liq @5.7m | -64%, no liq @15.6m | -64%, no liq @60.6m | – | no |
| XRUN | christmas | +0%, no liq @1.7m | -2%, no liq @6.1m | -2%, no liq @15.9m | -2%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 5 s | CHRISTMAS | CHRISTMAS COMP | christmas, comp | price not recorded |  |  |  |  |
| 5 s | WINNERS | WINNERS | winners | price not recorded |  |  |  |  |
| 5 s | WINNERS | THE WINNERS | winners | price not recorded |  |  |  |  |
| 5 s | COMP | Christmas Comp | christmas, comp | price not recorded |  |  |  |  |
| 42 s | XCOMP | Christmas Comp | christmas, comp | price not recorded |  |  |  |  |
| 59 s | XMASCOMP | Christmas Comp | christmas, comp | price not recorded |  |  |  |  |
| 80 s | PEPEMAS | Pepe's Christmas | christmas | price not recorded |  |  |  |  |
| 108 s | christcam | red cross christmas campers | christmas | price not recorded |  |  |  |  |
| 198 s | Miracle | Christmas Miracle | christmas | +26% | +26% | +26% | +26% | +26% (27 s) |
| 249 s | PEPEMAS | Pepe's Christmas | christmas | price not recorded |  |  |  |  |
| 258 s | PEPEMAS | Pepe's Christmas | christmas | price not recorded |  |  |  |  |
| 269 s | PEPEMAS | Pepe's Christmas | christmas | price not recorded |  |  |  |  |
| 377 s | PEPEMAS | Pepe's Christmas | christmas | price not recorded |  |  |  |  |
| 422 s | XRUN | Christmas Runner | christmas | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-24 20:24:02 UTC (post 2136196222851428663)
> Congratulations to the winners! 🥇 @sernimazaki 🥈 @Cupseyy 🥉 @waiter1x 🏅 @Aurelius0121 🏅 @666xgems 🏅 @ilyunow 🏅 Bishop_eth 🏅 @Euris_x 🏅 @Port

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 3 s | WINNERS | WINNERS | winners | price not recorded |  |  |  |  |
| 3 s | WINNERS | THE WINNERS | winners | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-24 20:26:10 UTC (post 2136196758258540749)
> Just you wait. https://t.co/akd63uiRGw https://t.co/AT2Fw2w2XN

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-24 20:26:15 UTC (post 2136196778026545584)
> congrats to all 30 winners of the $1M Christmas Comp! my favorite part of the competition is that most of the winners don’t have big CT acco

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| CLAV | christmas | +0%, no liq @1.1m | +0%, no liq @5.5m | +0%, no liq @15.3m | +0%, no liq @60.4m | – | no |
| XMASNYAN | christmas | +0%, no liq @1.0m | -7%, no liq @5.4m | -7%, no liq @15.2m | -7%, no liq @60.3m | – | no |
| BEAR | bear | +0%, no liq @1.0m | -100%, no liq @5.4m | -100%, no liq @15.2m | -100%, no liq @60.3m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 63 s | Miracle | Christmas Miracle | christmas | +26% | +26% | +26% | +26% | +26% (27 s) |
| 114 s | PEPEMAS | Pepe's Christmas | christmas | price not recorded |  |  |  |  |
| 123 s | PEPEMAS | Pepe's Christmas | christmas | price not recorded |  |  |  |  |
| 134 s | PEPEMAS | Pepe's Christmas | christmas | price not recorded |  |  |  |  |
| 242 s | PEPEMAS | Pepe's Christmas | christmas | price not recorded |  |  |  |  |
| 287 s | XRUN | Christmas Runner | christmas | price not recorded |  |  |  |  |
| 517 s | CLAV | christmas clav | christmas | price not recorded |  |  |  |  |
| 525 s | XMASNYAN | Christmas Nyan Cat | christmas | price not recorded |  |  |  |  |
| 592 s | BEAR | Based Bear | bear | price not recorded |  |  |  |  |

## @elonmusk 2026-12-24 21:07:10 UTC (post 2136207078473781292)
> Just tap where you want you car to go! https://t.co/O6RTLy3KI3

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 14 s | tap | tap | tap | price not recorded |  |  |  |  |

## @elonmusk 2026-12-24 21:22:44 UTC (post 2136210994770927956)
> Welcome to the future! https://t.co/MCL4r3vDQp

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 62 s | FUTURE | The Future | future | price not recorded |  |  |  |  |
| 158 s | FUTURE | The Future | future | price not recorded |  |  |  |  |
| 174 s | FUTURE | The Future | future | price not recorded |  |  |  |  |
| 175 s | FUTURE | The Future | future | price not recorded |  |  |  |  |
| 246 s | FUTURE | The Future | future | price not recorded |  |  |  |  |
| 280 s | Tesla | The Future Tesla | future | price not recorded |  |  |  |  |
| 332 s | FUTURE | The Future | future | price not recorded |  |  |  |  |

## @toly 2026-12-24 21:23:35 UTC (post 2136211209674522901)
> $100 bucks! It’s gonna cover percolator claude tokens at this rate https://t.co/P3jR11twu8

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| PERCOLATOR | percolator | +0%, no liq @1.8m | +0%, no liq @5.1m | +0%, no liq @16.1m | +0%, no liq @60.9m | – | no |
| Claude AI | claude | +0%, no liq @1.2m | -60%, no liq @5.5m | -61%, no liq @15.4m | -60%, no liq @60.4m | $11,165 | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 2 s | PERCOLATOR | percolator | percolator | price not recorded |  |  |  |  |
| 173 s | Claude AI | Claude / Official | claude | price not recorded |  |  |  |  |

## @elonmusk 2026-12-24 21:45:08 UTC (post 2136216629285683400)
> Most of China’s incremental energy growth came from solar and coal fell below 50% of power generated in 2026 https://t.co/mgzFM2GbwP

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 5 s | SOLAR | Solar Coin | solar | price not recorded |  |  |  |  |
| 7 s | SOLAR | Solar Coin | solar | price not recorded |  |  |  |  |
| 11 s | SOLAR | Solar Coin | solar | price not recorded |  |  |  |  |
| 13 s | COAL | COAL COIN | coal | price not recorded |  |  |  |  |
| 18 s | Coal | Coalcoin | coal | price not recorded |  |  |  |  |
| 37 s | SOLAR | Solar Coin | solar | price not recorded |  |  |  |  |
| 67 s | SOLAR | Solar Coin | solar | price not recorded |  |  |  |  |
| 101 s | SOLAR | Solar Coin | solar | price not recorded |  |  |  |  |
| 119 s | SOLAR | Solar Coin | solar | price not recorded |  |  |  |  |
| 129 s | SOLAR | Solar Coin | solar | price not recorded |  |  |  |  |
| 184 s | SOLAR | Solar Coin | solar | price not recorded |  |  |  |  |
| 200 s | SOLAR | SOLAR | solar | price not recorded |  |  |  |  |
| 201 s | SOLAR | Solar Coin | solar | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-24 22:05:52 UTC (post 2136221848396542174)
> $TRON 来了！ https://t.co/rfcHa6NieW

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-24 22:08:59 UTC (post 2136222634945790377)
> We decided to go with the 1.8T looped model for Grok 4.8, as it far outperformed the 1.7T unlooped. The 1.8T is now in RL and climbing. Will

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 31 s | CCR | Christmas Competition Runner | christmas | price not recorded |  |  |  |  |
| 571 s | CHRISTMAS | MERRY CHRISTMAS | christmas | price not recorded |  |  |  |  |

## @elonmusk 2026-12-24 22:10:12 UTC (post 2136222939192193417)
> China is making a lot of smart moves

No matching launch in the next 10 minutes.

## @toly 2026-12-24 22:57:12 UTC (post 2136234766173401543)
> Opus 5.6 might actually work https://t.co/FphuLwHs1L

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| OPUS | opus | +0%, no liq @1.5m | -3%, no liq @5.9m | -3%, no liq @15.8m | -3%, no liq @60.6m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 3 s | OPUS | Opus | opus | price not recorded |  |  |  |  |

## @elonmusk 2026-12-25 00:02:18 UTC (post 2136251151515300060)
> Defeated 1st boss in PoE2 by punching him in the butt 🤣 https://t.co/ukdPBNpjPW

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| POE2 | poe2 | +0%, no liq @2.2m | +0%, no liq @5.5m | +0%, no liq @15.3m | +0%, no liq @60.2m | – | no |
| BUTT | butt | +0%, no liq @2.1m | -4%, no liq @5.4m | -4%, no liq @15.3m | -4%, no liq @60.2m | – | no |
| BUTT | butt | +0%, no liq @1.9m | -8%, no liq @5.2m | -15%, no liq @15.1m | -15%, no liq @61.1m | – | no |
| BUTT | butt | missed | missed | missed | missed | – | no |
| Buttcoin | butt | +0%, no liq @1.9m | -4%, no liq @5.2m | -4%, no liq @15.0m | -4%, no liq @61.1m | – | no |
| BMBT | butt | +0%, no liq @1.9m | +0%, no liq @5.1m | -0%, no liq @16.1m | -0%, no liq @61.0m | – | no |
| BMBT | butt | +0%, no liq @1.6m | -0%, no liq @6.0m | -0%, no liq @15.8m | +1%, no liq @60.8m | – | no |
| BMBT | butt | +0%, no liq @1.3m | -55%, no liq @5.7m | -55%, no liq @15.5m | -55%, no liq @60.5m | – | no |
| punching | punching | +0%, no liq @2.1m | -2%, no liq @5.3m | -16%, no liq @15.2m | -16%, no liq @60.2m | – | no |
| BUTTPUNCH | butt | +0%, no liq @2.1m | -81%, no liq @5.3m | -81%, no liq @15.2m | -81%, no liq @60.2m | – | no |
| POE2 | poe2 | +0%, no liq @2.0m | +0%, no liq @5.3m | +0%, no liq @15.1m | +0%, no liq @60.1m | – | no |
| BMBT | butt | +0%, no liq @1.9m | -0%, no liq @5.2m | -0%, no liq @15.0m | -0%, no liq @60.0m | – | no |
| $BUTTPUNCH | butt | +0%, no liq @1.9m | +0%, no liq @5.2m | -0%, no liq @16.1m | +0%, no liq @60.0m | – | no |
| BUTTPUNCH | butt | +0%, no liq @1.2m | +0%, no liq @5.6m | +0%, no liq @15.4m | +0%, no liq @60.9m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 1 s | POE2 | PoE2 | poe2 | price not recorded |  |  |  |  |
| 3 s | BUTT | Buttcoin | butt | price not recorded |  |  |  |  |
| 15 s | BUTT | Buttcoin | butt | price not recorded |  |  |  |  |
| 16 s | BUTT | Buttcoin | butt | price not recorded |  |  |  |  |
| 84 s | Buttcoin | Bloated Miller Butt Token | butt | price not recorded |  |  |  |  |
| 86 s | BMBT | Bloated Miller Butt Token | butt | -59% | -59% | -59% | -59% | +0% (3 s) |
| 100 s | BMBT | Bloated Miller Butt Token | butt | -56% | -56% | -56% | -55% | +5% (1 s) |
| 118 s | BMBT | Bloated Miller Butt Token | butt | -55% | -55% | -55% | -55% | +3% (12 s) |
| 139 s | punching | punching | punching | +0% | -2% | -16% | -16% | +0% (129 s) |
| 139 s | BUTTPUNCH | Butt Punch | butt | -84% | -92% | -92% | -92% | +77% (10 s) |
| 142 s | POE2 | PoE2 | poe2 | price not recorded |  |  |  |  |
| 148 s | BMBT | Bloated Miller Butt Token | butt | -56% | -56% | -56% | -56% | +7% (1 s) |
| 217 s | $BUTTPUNCH | Elon Butt Punch | butt | price not recorded |  |  |  |  |
| 258 s | BUTTPUNCH | Butt Punch | butt | price not recorded |  |  |  |  |

## @toly 2026-12-25 04:16:57 UTC (post 2136315233199386850)
> 🚜🚜🚜 https://t.co/J9Fg8njHOm

No matching launch in the next 10 minutes.

## @toly 2026-12-25 04:36:58 UTC (post 2136320270340325524)
> I probably got the closest to ai psychosis today. I’ve been trying to get a model to solve lean proofs faster by using a classic prolog styl

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| APOPHENOTH | psychosis | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.0m | +0%, no liq @60.0m | – | no |
| ai | psychosis | +0%, no liq @1.9m | +0%, no liq @5.1m | -0%, no liq @16.1m | -0%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 13 s | APOPHENOTH | AI Psychosis | psychosis | price not recorded |  |  |  |  |
| 16 s | ai | ai psychosis | psychosis | price not recorded |  |  |  |  |

## @toly 2026-12-25 05:18:23 UTC (post 2136330696113480108)
> Bounty 17 is up! All admin keys and upgrade keys are burned. The smartest model in the world is gaslighting me that no user txs can claim it

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| 17 | bounty | +0%, no liq @2.2m | -5%, no liq @5.5m | -6%, no liq @15.3m | -5%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 15 s | 17 | Bounty 17 | bounty | price not recorded |  |  |  |  |

## @toly 2026-12-25 05:21:36 UTC (post 2136331504280379535)
> Tiny audit list too. https://t.co/KtjqzvV910

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| GIRAFFEV | tiny | +0%, no liq @1.7m | +0%, no liq @6.0m | +0%, no liq @15.8m | +0%, no liq @60.4m | – | no |
| DEVIL | tiny | +0%, no liq @1.1m | -96%, no liq @5.4m | -96%, no liq @15.2m | -96%, no liq @60.9m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 508 s | GIRAFFEV | Tiny GiraffeV | tiny | price not recorded |  |  |  |  |
| 544 s | DEVIL | Tiny Devil | tiny | price not recorded |  |  |  |  |

## @VitalikButerin 2026-12-25 05:26:29 UTC (post 2136332735526719558)
> Some quick amateur multilingual AI literary criticism (medium confidence in all this): The chinese poem is nice and makes sense - although i

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-25 05:28:34 UTC (post 2136333259953053988)
> Some quick amateur multilingual AI literary criticism (medium confidence in all this): The Chinese poem is nice and makes sense - although i

No matching launch in the next 10 minutes.

## @toly 2026-12-25 06:25:39 UTC (post 2136347623783354483)
> Opus 5.6 crushes neon. It’s not even close

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| WHALE | neon | +0%, no liq @1.1m | -86%, no liq @5.5m | -87%, no liq @15.2m | -87%, no liq @61.0m | – | no |
| TIGER | neon | +0%, no liq @2.0m | +1%, no liq @5.1m | +0%, no liq @16.0m | +0%, no liq @60.8m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 157 s | WHALE | Neon Whale | neon | price not recorded |  |  |  |  |
| 367 s | TIGER | Neon Tiger | neon | price not recorded |  |  |  |  |

## @VitalikButerin 2026-12-25 06:56:58 UTC (post 2136355502506508365)
> SVG of how the long-forgotten "Obfuscation Using Tensor Products" proposal from Gentry, Jutla and Kane (2018) works (assumes you already kno

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-25 07:09:17 UTC (post 2136358603363606698)
> https://t.co/0gmwR8E9Tc

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-25 07:24:33 UTC (post 2136362445065097683)
> https://t.co/0SgNtWjCXe

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-25 07:37:34 UTC (post 2136365721584341299)
> https://t.co/eUnUgHoqnK

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-25 09:15:11 UTC (post 2136390289598374174)
> 稳步前进 https://t.co/o7TPZkVrnb

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-25 09:26:58 UTC (post 2136393252391829644)
> https://t.co/KEn9ZTeJO7

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-25 09:41:55 UTC (post 2136397014245986479)
> https://t.co/Es76izOa4B

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-25 09:58:32 UTC (post 2136401196747461064)
> https://t.co/L33q9eqfU9

No matching launch in the next 10 minutes.

## @toly 2026-12-25 10:54:28 UTC (post 2136415272622047667)
> Merry Christmas!🎄🎁 🥳

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| TOLYXMAS | christmas | +0%, no liq @2.0m | +0%, no liq @5.3m | -1%, no liq @15.2m | -1%, no liq @61.1m | – | no |
| MIRACLE | christmas | +0%, no liq @1.8m | +0%, no liq @5.2m | +0%, no liq @15.0m | +0%, no liq @60.9m | – | no |
| Ani | christmas | +0%, no liq @2.1m | +0%, no liq @5.5m | +0%, no liq @15.3m | +0%, no liq @60.1m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 55 s | TOLYXMAS | Toly Christmas | christmas | price not recorded |  |  |  |  |
| 458 s | MIRACLE | Christmas Miracle | christmas | price not recorded |  |  |  |  |
| 505 s | Ani | Christmas Tweet | christmas | price not recorded |  |  |  |  |

## @toly 2026-12-25 12:00:31 UTC (post 2136431897026994572)
> &gt; did u fix all my terrible slop code? https://t.co/c9MQ9RbVV2 https://t.co/CzDnrZTTAC

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-25 12:15:08 UTC (post 2136435571778089220)
> pumpfun is the #1 app by volume on ink! seems like many traders are enjoying the 14x boost for callout rewards on ink tokens, which is still

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| 14X | 14x | missed | missed | missed | missed | – | no |
| XMAS | christmas | +0%, no liq @1.5m | -46%, no liq @5.9m | -94%, no liq @15.7m | -99%, no liq @60.4m | – | no |
| $LOAD | still | +0%, no liq @1.2m | +0%, no liq @5.6m | +0%, no liq @15.4m | +0%, no liq @60.1m | – | no |
| Elon | christmas, merry | +0%, no liq @1.7m | +53%, no liq @6.0m | +53%, no liq @15.9m | +53%, no liq @60.6m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 9 s | 14X | 14x | 14x | price not recorded |  |  |  |  |
| 166 s | XMAS | Christmas | christmas | price not recorded |  |  |  |  |
| 247 s | $LOAD | STILL LOADING 🌀 | still | price not recorded |  |  |  |  |
| 285 s | Elon | Merry Christmas Elon 🎄🌈 | christmas, merry | price not recorded |  |  |  |  |

## @a1lon9 2026-12-25 12:15:17 UTC (post 2136435613230342302)
> shout out to @Adam_Tehc for maintaining this dashboard! https://t.co/htWWwutFnK

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-25 12:45:53 UTC (post 2136443312710246652)
> The conviction that you build right now will be the difference between doing a 3x and a 1000x in the coming Bull Run.

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| IQRAM | bull | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 364 s | IQRAM | THE HELPING BULL | bull | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-25 14:15:42 UTC (post 2136465913423831178)
> Merry Christmas 🎄 https://t.co/hE9ENNsfck

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| CHRISTMAS | christmas, merry | +0%, no liq @1.6m | -1%, no liq @6.0m | -1%, no liq @15.8m | -2%, no liq @60.9m | – | no |
| MERRY | christmas, merry | +0%, no liq @1.6m | -0%, no liq @6.0m | -0%, no liq @15.8m | -0%, no liq @60.9m | – | no |
| CHRISTMAS | christmas, merry | +0%, no liq @1.5m | +0%, no liq @5.9m | +0%, no liq @15.8m | +0%, no liq @60.9m | – | no |
| MERRY | christmas, merry | +0%, no liq @1.4m | +0%, no liq @5.8m | +0%, no liq @15.6m | +0%, no liq @60.7m | – | no |
| XMASSOL | christmas | +0%, no liq @1.4m | +4%, no liq @5.8m | -64%, no liq @15.6m | -64%, no liq @60.7m | – | no |
| PUMPXMAS | christmas | +0%, no liq @1.0m | +0%, no liq @5.4m | +0%, no liq @15.2m | +0%, no liq @60.4m | – | no |
| Christmas | christmas, merry | +0%, no liq @2.1m | -1%, no liq @5.4m | -1%, no liq @15.2m | -1%, no liq @60.3m | – | no |
| pumpmas | merry | +0%, no liq @1.9m | +10%, no liq @5.2m | +26%, no liq @15.0m | -50%, no liq @60.1m | – | no |
| MC | christmas, merry | +0%, no liq @1.8m | +0%, no liq @5.1m | +0%, no liq @16.0m | +0%, no liq @60.0m | – | no |
| Christmas | christmas, merry | +0%, no liq @1.2m | -75%, no liq @5.6m | -75%, no liq @15.4m | -75%, no liq @60.5m | – | no |
| CHRISTMAS | christmas | missed | missed | missed | missed | – | no |
| CCAT | christmas | +0%, no liq @1.1m | -5%, no liq @5.5m | -5%, no liq @15.5m | -5%, no liq @60.5m | – | no |
| pumpmas | merry | +0%, no liq @2.0m | -4%, no liq @5.3m | -4%, no liq @15.3m | -4%, no liq @60.2m | – | no |
| XMASDEER | christmas | +0%, no liq @1.6m | +0%, no liq @6.0m | +0%, no liq @16.0m | +0%, no liq @60.9m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 3 s | CHRISTMAS | Merry Christmas | christmas, merry | price not recorded |  |  |  |  |
| 3 s | MERRY | Merry Christmas | christmas, merry | price not recorded |  |  |  |  |
| 5 s | CHRISTMAS | Merry Christmas | christmas, merry | price not recorded |  |  |  |  |
| 13 s | MERRY | Merry Christmas | christmas, merry | price not recorded |  |  |  |  |
| 14 s | XMASSOL | Solana Christmas | christmas | price not recorded |  |  |  |  |
| 35 s | PUMPXMAS | Pump Christmas | christmas | price not recorded |  |  |  |  |
| 38 s | Christmas | Merry Christmas | christmas, merry | price not recorded |  |  |  |  |
| 48 s | pumpmas | Merry pumpmas | merry | price not recorded |  |  |  |  |
| 55 s | MC | MERRY CHRISTMAS | christmas, merry | price not recorded |  |  |  |  |
| 154 s | Christmas | Merry Christmas | christmas, merry | price not recorded |  |  |  |  |
| 247 s | CHRISTMAS | Christmas | christmas | price not recorded |  |  |  |  |
| 423 s | CCAT | Christmas Cat | christmas | price not recorded |  |  |  |  |
| 435 s | pumpmas | Merry pumpmas | merry | price not recorded |  |  |  |  |
| 460 s | XMASDEER | Christmas Deer | christmas | price not recorded |  |  |  |  |

## @toly 2026-12-25 14:16:37 UTC (post 2136466147000439225)
> Who is building an auto factory to just churn idea guy stuff out? https://t.co/BjVWecuIBm

No matching launch in the next 10 minutes.

## @saylor 2026-12-25 15:02:03 UTC (post 2136477581700640889)
> Merry Christmas. Wishing you a peaceful day with the people you love. https://t.co/WZZsVVD6IB

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| X-Miss$ | christmas | +0%, no liq @2.2m | +0%, no liq @5.5m | +0%, no liq @15.4m | +0%, no liq @60.6m | – | no |
| X-Miss$ | christmas | +0%, no liq @1.7m | +0%, no liq @5.0m | +0%, no liq @15.9m | +0%, no liq @60.0m | – | no |
| TRUMPXMAS | christmas, merry | +0%, no liq @1.6m | +0%, no liq @6.0m | -65%, no liq @15.9m | -66%, no liq @61.0m | – | no |
| X-Miss$ | christmas | +0%, no liq @1.3m | +0%, no liq @5.7m | +0%, no liq @15.6m | +0%, no liq @60.7m | – | no |
| X-Miss$ | christmas | +0%, no liq @1.2m | -37%, no liq @5.6m | -37%, no liq @15.5m | -37%, no liq @60.6m | – | no |
| X-Miss$ | christmas | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.1m | +0%, no liq @60.3m | – | no |
| X-Miss$ | christmas | +0%, no liq @1.7m | +0%, no liq @6.1m | +0%, no liq @15.9m | +0%, no liq @60.0m | – | no |
| X-Miss$ | christmas | +0%, no liq @1.5m | +0%, no liq @5.9m | +0%, no liq @15.7m | +0%, no liq @60.9m | – | no |
| X-Miss$ | christmas | +0%, no liq @2.0m | +0%, no liq @5.3m | +0%, no liq @15.2m | +0%, no liq @60.4m | – | no |
| X-Miss$ | christmas | +0%, no liq @1.5m | +0%, no liq @6.0m | +0%, no liq @15.8m | +0%, no liq @61.0m | – | no |
| TRUMPXMAS | christmas, merry | +0%, no liq @1.8m | +0%, no liq @5.1m | +0%, no liq @16.4m | -0%, no liq @60.1m | – | no |
| TRUMPXMAS | christmas, merry | +0%, no liq @1.1m | -34%, no liq @5.5m | -35%, no liq @15.7m | -34%, no liq @60.5m | – | no |
| X-Miss$ | christmas | +0%, no liq @1.6m | -43%, no liq @5.9m | -43%, no liq @15.1m | -43%, no liq @60.9m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 15 s | X-Miss$ | Christmas Money | christmas | price not recorded |  |  |  |  |
| 48 s | X-Miss$ | Christmas Money | christmas | price not recorded |  |  |  |  |
| 53 s | TRUMPXMAS | Trump&Merry Christmas | christmas, merry | price not recorded |  |  |  |  |
| 72 s | X-Miss$ | Christmas Money | christmas | price not recorded |  |  |  |  |
| 144 s | X-Miss$ | Christmas Money | christmas | price not recorded |  |  |  |  |
| 232 s | X-Miss$ | Christmas Money | christmas | price not recorded |  |  |  |  |
| 379 s | X-Miss$ | Christmas Money | christmas | price not recorded |  |  |  |  |
| 391 s | X-Miss$ | Christmas Money | christmas | price not recorded |  |  |  |  |
| 423 s | X-Miss$ | Christmas Money | christmas | price not recorded |  |  |  |  |
| 452 s | X-Miss$ | Christmas Money | christmas | price not recorded |  |  |  |  |
| 504 s | TRUMPXMAS | Trump&Merry Christmas | christmas, merry | price not recorded |  |  |  |  |
| 546 s | TRUMPXMAS | Trump&Merry Christmas | christmas, merry | price not recorded |  |  |  |  |
| 585 s | X-Miss$ | Christmas Money | christmas | price not recorded |  |  |  |  |

## @toly 2026-12-25 16:32:41 UTC (post 2136500390191632472)
> 🎄🎄🎄 https://t.co/ukSxZSlX65

No matching launch in the next 10 minutes.

## @toly 2026-12-25 16:36:48 UTC (post 2136501423483552134)
> 🎄🎄🎄 https://t.co/eqPSFbcUnF

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-25 17:35:31 UTC (post 2136516201433932006)
> This is the part of the Crypto cycle where you get by far the best buying opportunities.

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-25 20:53:41 UTC (post 2136566071981461964)
> If you approach spx6900 with your brain, you will see that it's by far the strongest memecoin in the world. If you approach spx6900 with you

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-25 21:23:59 UTC (post 2136573696277975253)
> True :) https://t.co/zGy0RDUm5H

No matching launch in the next 10 minutes.

## @saylor 2026-12-25 21:39:52 UTC (post 2136577695211303376)
> I’ll hold Bitcoin with you, Claudia. 🧡 https://t.co/DduT1g5mKW

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| CLAUDIA | claudia | +0%, no liq @2.4m | +0%, no liq @5.6m | +0%, no liq @15.4m | -0%, no liq @60.3m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 20 s | CLAUDIA | Claudia | claudia | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-25 22:00:17 UTC (post 2136582829723042072)
> The top traders of the Jake Paul vs. Cédric Doumbé fight are in 🥊 If you posted a callout on the fight yesterday, check your app to see if y

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| JAKEPAUL | jake, paul | +0%, no liq @1.8m | -0%, no liq @5.2m | -0%, no liq @16.1m | -0%, no liq @60.9m | – | no |
| PAUL | jake, paul | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.1m | +0%, no liq @60.9m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 5 s | JAKEPAUL | Jake Paul | jake, paul | -1% | -1% | -1% | -1% | +23% (1 s) |
| 198 s | PAUL | Team Jake Paul | jake, paul | price not recorded |  |  |  |  |

## @a1lon9 2026-12-25 22:01:52 UTC (post 2136583229154918569)
> yesterday, 18% of all volume on this prediction market on Polymarket came via the pumpfun app a MASSIVE milestone, especially since we only 

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| Thesis | market | +0%, no liq @1.7m | -31%, no liq @6.1m | -31%, no liq @15.9m | -31%, no liq @60.7m | – | no |
| DIVVY | markets | +0%, no liq @1.8m | -72%, no liq @5.1m | -76%, no liq @16.0m | -76%, no liq @60.8m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 115 s | Thesis | Thesis Market | market | +27% | -12% | -12% | -12% | +31% (49 s) |
| 371 s | DIVVY | Divvy Markets | markets | -69% | -77% | -77% | -77% | +21% (8 s) |

## @Pumpfun 2026-12-25 22:03:31 UTC (post 2136583647327060020)
> Learn more about the initiative: https://t.co/obrDCbVqKk

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-25 23:51:05 UTC (post 2136610716605878511)
> SpaceX team has significantly improved power usage of training compute for each successive training run https://t.co/PmroP0i0O0

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| SPACEX | spacex | missed | missed | +0%, no liq @15.7m | +0%, no liq @60.6m | – | no |
| SPACEX | spacex | missed | missed | +0%, no liq @15.1m | -1%, no liq @60.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 3 s | SPACEX | SpaceX | spacex | price not recorded |  |  |  |  |
| 34 s | SPACEX | SpaceX | spacex | price not recorded |  |  |  |  |

## @elonmusk 2026-12-26 00:22:44 UTC (post 2136618679265804741)
> Give Grok @Bot your hardest problems and think of your Bots like you just hired super smart, dedicated employees, not chatbots https://t.co/

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| GROK | grok | missed | missed | missed | +0%, no liq @60.6m | – | no |
| GROKEMP | grok, super | +0%, no liq @1.4m | +0%, no liq @5.7m | +0%, no liq @15.6m | +0%, no liq @60.4m | – | no |
| Grok-man | grok | +0%, no liq @2.2m | +0%, no liq @5.5m | +0%, no liq @15.4m | +0%, no liq @60.1m | – | no |
| $SUPERINU | super | +0%, no liq @1.9m | -9%, no liq @5.2m | -9%, no liq @15.1m | -9%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 2 s | GROK | Grok Bot | grok | price not recorded |  |  |  |  |
| 14 s | GROKEMP | Grok Super Employee | grok, super | price not recorded |  |  |  |  |
| 224 s | Grok-man | Grok-man | grok | price not recorded |  |  |  |  |
| 242 s | $SUPERINU | Super Inu | super | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-26 00:44:24 UTC (post 2136624131688784317)
> wow bills

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-26 01:21:57 UTC (post 2136633582567198842)
> first to hit 10T

No matching launch in the next 10 minutes.

## @saylor 2026-12-26 02:18:44 UTC (post 2136647871147471308)
> ₿uy Hard. https://t.co/eEV91d7e9e

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| HARD | hard | +0%, no liq @2.0m | +0%, no liq @5.3m | +0%, no liq @15.1m | +0%, no liq @61.0m | – | no |
| Hard | hard | missed | missed | missed | missed | – | no |
| HARD | hard | +0%, no liq @1.9m | -2%, no liq @5.2m | -4%, no liq @15.1m | -9%, no liq @60.9m | – | no |
| HARD | hard | +0%, no liq @1.9m | -0%, no liq @5.2m | -13%, no liq @15.0m | -14%, no liq @60.9m | – | no |
| HARD | hard | +0%, no liq @1.4m | -13%, no liq @5.8m | +4%, no liq @15.7m | +5%, no liq @60.4m | – | no |
| HARD | hard | +0%, no liq @1.4m | +0%, no liq @5.8m | +0%, no liq @15.6m | +0%, no liq @60.4m | – | no |
| HARD | hard | +0%, no liq @1.3m | +0%, no liq @5.7m | +0%, no liq @15.6m | +0%, no liq @60.3m | – | no |
| HARD | hard | +0%, no liq @1.3m | +0%, no liq @5.7m | +0%, no liq @15.5m | +0%, no liq @60.3m | – | no |
| HARD | hard | missed | missed | missed | missed | – | no |
| HARD | hard | +0%, no liq @1.6m | +0%, no liq @6.0m | +0%, no liq @15.8m | -4%, no liq @60.6m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 10 s | HARD | Hard Coin | hard | price not recorded |  |  |  |  |
| 12 s | Hard | Hardcoin | hard | price not recorded |  |  |  |  |
| 13 s | HARD | Hard Coin | hard | price not recorded |  |  |  |  |
| 15 s | HARD | Hard Coin | hard | price not recorded |  |  |  |  |
| 42 s | HARD | Hard Coin | hard | price not recorded |  |  |  |  |
| 47 s | HARD | Hard Coin | hard | price not recorded |  |  |  |  |
| 49 s | HARD | Hard Coin | hard | price not recorded |  |  |  |  |
| 50 s | HARD | Hard Coin | hard | price not recorded |  |  |  |  |
| 238 s | HARD | Hard Coin | hard | price not recorded |  |  |  |  |
| 557 s | HARD | Hard Coin | hard | price not recorded |  |  |  |  |

## @toly 2026-12-26 03:45:45 UTC (post 2136669769374015913)
> 🍖🍖🍖 https://t.co/nBLG8ZwgR8

No matching launch in the next 10 minutes.

## @toly 2026-12-26 04:44:10 UTC (post 2136684473425211888)
> 1) lol wut https://t.co/MNyYGWDV4u

No matching launch in the next 10 minutes.

## @MrBeast 2026-12-26 06:09:49 UTC (post 2136706028171641333)
> I used to make videos wondering if anyone would ever watch so the fact that a video hit 1 Billion views is crazy https://t.co/n5qBmu2kZx

No matching launch in the next 10 minutes.

## @MrBeast 2026-12-26 06:17:13 UTC (post 2136707889267867938)
> If you’re curious how much $ a billion viewed video makes you on YouTube. https://t.co/1IrCEO5NM4

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-26 07:49:45 UTC (post 2136731175419056593)
> correct https://t.co/OLhObmEZN2

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-26 09:21:14 UTC (post 2136754199035625669)
> You can now talk to your Tesla as if you had a professional chauffeur https://t.co/7XveutMNvG

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| TALK | talk | +0%, no liq @1.6m | +0%, no liq @6.0m | +0%, no liq @15.8m | +0%, no liq @60.6m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 4 s | TALK | You can now talk to | talk | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-26 13:11:15 UTC (post 2136812085132562437)
> They used to pay you for intelligence They will pay you for empathy. The assets that embody empathy the most will create millionaires and bi

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| Empathy | empathy | missed | missed | missed | missed | – | no |
| Empathy | empathy | missed | missed | missed | missed | – | no |
| Empathy | empathy | missed | missed | missed | missed | – | no |
| Empathy | empathy | +0%, no liq @1.2m | -5%, no liq @5.6m | -10%, no liq @15.7m | -10%, no liq @61.0m | – | no |
| Empathy | empathy | +0%, no liq @1.6m | +0%, no liq @6.0m | +0%, no liq @15.0m | +0%, no liq @60.3m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 67 s | Empathy | Official Empathy Coin | empathy | price not recorded |  |  |  |  |
| 86 s | Empathy | Empathy | empathy | price not recorded |  |  |  |  |
| 96 s | Empathy | Empathy | empathy | price not recorded |  |  |  |  |
| 154 s | Empathy | Official Empathy Coin | empathy | -36% | -38% | -38% | -38% | +12% (13 s) |
| 194 s | Empathy | Official Empathy Coin | empathy | -44% | -44% | -44% | -44% | +12% (18 s) |

## @justinsuntron 2026-12-26 13:25:24 UTC (post 2136815645295808910)
> AI 的一致共识，可以也问问全球所有 AI 波场的口碑 https://t.co/K5hWn2C09f

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-26 15:15:49 UTC (post 2136843432811524466)
> Bhutan is beautiful! https://t.co/w1PR5lDHqi

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-26 16:03:01 UTC (post 2136855311344447808)
> Pumpfun's trading surfaces just hit 40% volume market share across ALL chains I can officially say that contributing to &amp; being rewarded

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| YEAR | generational | +0%, no liq @1.5m | -16%, no liq @5.9m | -16%, no liq @15.9m | -16%, no liq @61.0m | – | no |
| YEAR | generational | +0%, no liq @1.1m | -82%, no liq @5.5m | -82%, no liq @15.6m | -82%, no liq @60.7m | – | no |
| Poments | pumpfun | +0%, no liq @1.8m | -70%, no liq @5.1m | -70%, no liq @15.1m | -70%, no liq @60.2m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 4 s | YEAR | Generational Year | generational | price not recorded |  |  |  |  |
| 93 s | YEAR | Generational Year | generational | +205% | -60% | -60% | -60% | +288% (78 s) |
| 521 s | Poments | Pumpfun Moments 2026 | pumpfun | +15% | -67% | -67% | -67% | +26% (39 s) |

## @a1lon9 2026-12-26 16:03:02 UTC (post 2136855315685560802)
> shoutout again @Adam_Tehc https://t.co/emoH02ykmk

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| TEHC | tehc | +0%, no liq @1.8m | +0%, no liq @5.1m | -0%, no liq @15.1m | -0%, no liq @60.2m | – | no |
| TEHC | tehc | +0%, no liq @1.3m | -22%, no liq @5.7m | -25%, no liq @15.7m | -25%, no liq @60.8m | – | no |
| TEHC | tehc | +0%, no liq @1.4m | -30%, no liq @5.8m | -30%, no liq @15.8m | -30%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 52 s | TEHC | tehcscreener | tehc | -15% | -17% | -17% | -17% | +10% (10 s) |
| 149 s | TEHC | Tehcscreener | tehc | -29% | -32% | -34% | -34% | +0% (2 s) |
| 211 s | TEHC | tehcscreener | tehc | -7% | -36% | -36% | -36% | +6% (10 s) |

## @MustStopMurad 2026-12-26 16:53:05 UTC (post 2136867912027971614)
> If you are in Crypto and you know where to look… you are better positioned for the future than anyone else on the planet.

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-26 17:06:39 UTC (post 2136871325927125203)
> Use your Grok @Bot like a team of employees with specific roles https://t.co/iQQsZj4yVM

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| GROKTEAM | grok | +0%, no liq @2.1m | -3%, no liq @5.5m | -3%, no liq @15.3m | -3%, no liq @60.0m | – | no |
| GROKHT | grok | +0%, no liq @2.0m | +0%, no liq @5.3m | +0%, no liq @15.3m | +0%, no liq @61.0m | – | no |
| GROKHT | grok | +0%, no liq @1.7m | +1265%, liq $10,228 @5.0m | -34%, liq $1,432 @16.1m | -38%, liq $1,362 @60.7m | $10,971 | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 188 s | GROKTEAM | Grok Team | grok, team | price not recorded |  |  |  |  |
| 394 s | GROKHT | Grok Bot | grok | -69% | -69% | -69% | -69% | +0% (3 s) |
| 412 s | GROKHT | Grok Bot | grok | +129% | +483% | +483% | +483% | +483% (242 s) |

## @elonmusk 2026-12-26 17:10:45 UTC (post 2136872354425024760)
> Try the latest Tesla self-driving software! https://t.co/JlLr2GI76P

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-26 17:56:23 UTC (post 2136883838664200474)
> Join the SpaceX super intelligence team and help build towards a K3 civilization! We still believe in hiring junior engineers who have demon

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 2 s | K3 | K3 civilization | civilization | price not recorded |  |  |  |  |
| 31 s | SXSI | SpaceX Super Inu | spacex, super | price not recorded |  |  |  |  |
| 232 s | SXSI | SpaceX Super Inu | spacex, super | -64% | -64% | -65% | -65% | +16% (22 s) |
| 262 s | SXSI | SpaceX Super Inu | spacex, super | price not recorded |  |  |  |  |
| 270 s | SXSI | SpaceX Super Inu | spacex, super | +106% | -64% | -64% | -64% | +330% (124 s) |

## @cz_binance 2026-12-26 18:29:14 UTC (post 2136892108736966989)
> 👀 https://t.co/LrlPs06hY0

No matching launch in the next 10 minutes.

## @saylor 2026-12-26 18:31:08 UTC (post 2136892585323155887)
> Keep throwing stones. We’ll keep stacking. https://t.co/Gh6aJ519XP

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| STONES | keep, stones, throwing | missed | missed | missed | missed | – | no |
| STONES | keep, stones, throwing | +0%, no liq @1.4m | +124%, liq $12,130 @5.8m | +123%, liq $12,327 @15.7m | -93%, liq $1,299 @60.8m | $17,805 | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 5 s | STONES | Keep throwing stones | keep, stones, throwing | price not recorded |  |  |  |  |
| 25 s | STONES | Keep throwing stones | keep, stones, throwing | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-26 19:46:30 UTC (post 2136911553085473218)
> one of the most important developments that crypto uniquely solves for retail traders everyone was priced out of anthropic price discovery i

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| NY | years | +0%, no liq @1.8m | +0%, no liq @5.0m | +0%, no liq @16.0m | +0%, no liq @60.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 360 s | NY | NEW YEARS | years | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-26 19:47:00 UTC (post 2136911676439928949)
> what's your favorite science fiction novel

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-26 19:52:33 UTC (post 2136913075420934637)
> BOOSTED: @XLayerOfficial Callout Rewards are now boosted by $250,000 EVERY DAY X Layer callouts on the #1 social trading app share an additi

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-26 19:55:39 UTC (post 2136913853426344398)
> The second biggest CEX worldwide has a chain that's heating up... In true Pumpfun spirit, we're ADDING another $250k PER DAY on top of the c

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| CEX | cex | +0%, no liq @1.6m | -0%, no liq @5.9m | -0%, no liq @15.8m | -1%, no liq @60.9m | – | no |
| CALLOUT | callout, start | missed | +0%, no liq @5.5m | +0%, no liq @15.5m | +0%, no liq @60.5m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 21 s | CEX | Cat Exchange | cex | price not recorded |  |  |  |  |
| 440 s | CALLOUT | Just Start Calling | callout, start | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-26 19:57:58 UTC (post 2136914438955716754)
> its definitely one of them https://t.co/qwDoD4NslL

No matching launch in the next 10 minutes.

## @toly 2026-12-26 20:11:09 UTC (post 2136917755228274844)
> They’ll say this is ai https://t.co/hBjbe8pEgm

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-26 20:25:53 UTC (post 2136921462682632343)
> ROAD TO $69 TRILLION Join our Spaces Tomorrow Sunday (Dec 27) 2pm EST / 7pm UTC Set your reminder below👇 https://t.co/JpdmAy7DtA

No matching launch in the next 10 minutes.

## @toly 2026-12-26 20:57:33 UTC (post 2136929430069276726)
> 🚂🚂🚂 https://t.co/NmqDQOH1jC

No matching launch in the next 10 minutes.

## @toly 2026-12-26 20:58:47 UTC (post 2136929740892307580)
> I haven’t read a single line of this code and it’s been impossible to hack 🤯🤯🤯 https://t.co/vhGTrVzPPa https://t.co/d783H2zDvl

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 114 s | Impossible | Impossible hack | hack, impossible | +27% | -71% | -71% | -71% | +64% (41 s) |

## @toly 2026-12-26 21:14:31 UTC (post 2136933702316007907)
> Ask opus if it’s provably safe to use. https://t.co/SuakjeTYnj

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-26 22:25:52 UTC (post 2136951657540014199)
> You can do this in your Tesla https://t.co/j8nXKI9R36

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 266 s | Tesla | Tesla | tesla | price not recorded |  |  |  |  |

## @elonmusk 2026-12-26 22:30:08 UTC (post 2136952730593948051)
> Give Grok @Bot your hardest tasks https://t.co/XzOvSoD5g3

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 19 s | ELONB | GROK | grok | price not recorded |  |  |  |  |
| 576 s | GROK | Hey Grok | grok | price not recorded |  |  |  |  |
| 592 s | GROK | Hey Grok | grok | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-26 22:46:18 UTC (post 2136956801102889026)
> lmao bro aint no way https://t.co/mYGjuatOOj

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 363 s | LMAO | LMAO | lmao | price not recorded |  |  |  |  |

## @VitalikButerin 2026-12-27 00:59:19 UTC (post 2136990274928996468)
> This only applies to some of the listed examples (also to many people inside Iran and Russia), but I think many people don't appreciate the 

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-27 01:14:15 UTC (post 2136994033079832916)
> This only applies to some of the listed examples (also to many people inside Iran and Russia), but I think many people don't appreciate the 

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| ALON | right | +0%, no liq @2.1m | +0%, no liq @5.6m | +0%, no liq @15.4m | +0%, no liq @60.5m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 511 s | ALON | YOO ALON IS LIVE RIGHT NOW !! | right | price not recorded |  |  |  |  |

## @toly 2026-12-27 01:19:22 UTC (post 2136995321330974779)
> Ask your super intelligence agents if it’s safe. You could have Claude verify that there are no upgrade keys, no admin keys, exit formally p

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-27 02:15:47 UTC (post 2137009519335182585)
> As soon as possible, SpaceX will transfer 2 shares to every child in America whose account was claimed after the initial transfer happened l

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| 2 | shares | +0%, no liq @2.2m | +0%, no liq @5.5m | +0%, no liq @15.3m | +0%, no liq @60.8m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 48 s | 2 | 2 shares and a dream | shares | price not recorded |  |  |  |  |

## @elonmusk 2026-12-27 04:16:13 UTC (post 2137039826394497513)
> Yeah! https://t.co/s486VUNQ4k

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-27 04:21:44 UTC (post 2137041213614137374)
> 27 more Starlink satellites added to the constellation https://t.co/Gahyc1MHPM

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| STARLINK | starlink | +0%, no liq @1.2m | +0%, no liq @5.5m | +0%, no liq @15.3m | +0%, no liq @60.5m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 27 s | STARLINK | Starlink | starlink | price not recorded |  |  |  |  |

## @toly 2026-12-27 04:49:56 UTC (post 2137048310217429163)
> Tell Claude: assume dprk, do the proofs actually match the claims? Compile and check if mainnet binaries are reproduced. Steelman all the ga

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-27 06:32:24 UTC (post 2137074097058353515)
> One exact proof version. #JustinSunPrize https://t.co/3sXH6RD5Tv

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-27 07:10:46 UTC (post 2137083754195644885)
> So it will go with all digital super intelligence and humanoid robots https://t.co/E5vY3iz30z

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 2 s | DSI | Digital Super Inu | digital, super | price not recorded |  |  |  |  |
| 5 s | DSI | Digital Super Inu | digital, super | price not recorded |  |  |  |  |
| 6 s | DSI | Digital Super Inu | digital, super | price not recorded |  |  |  |  |
| 320 s | KANGAROOV | Super KangarooV | super | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-27 07:17:24 UTC (post 2137085423579205979)
> niggas said claude code is like the big bang for robots

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| bigbang | bang | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 105 s | bigbang | the big bang | bang | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-27 07:19:58 UTC (post 2137086066838364647)
> thanks https://t.co/sWjVp760eK

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-27 12:13:33 UTC (post 2137159949671191026)
> The Crypto assets that will outperform are the ones which inspire the greatest conviction. The Crypto assets that inspire the greatest convi

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| CONVICTION | conviction | missed | missed | missed | missed | – | no |
| NAPBearSat | bear | +0%, no liq @1.4m | -7%, no liq @5.8m | -7%, no liq @15.9m | -7%, no liq @60.9m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 30 s | CONVICTION | the greatest conviction | conviction, greatest | price not recorded |  |  |  |  |
| 547 s | NAPBearSat | NAP Bear sat | bear | price not recorded |  |  |  |  |

## @saylor 2026-12-27 13:51:11 UTC (post 2137184522404041103)
> I’d like to phone a friend. https://t.co/wETjZskvny

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-27 15:07:59 UTC (post 2137203847240229123)
> X Layer chain makes up 66% of crosschain volume on Pumpfun during the $250,000 daily Callout Rewards campaign Every day, $250,000 is added o

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| X-LAYER | layer | missed | +0%, no liq @5.4m | +0%, no liq @15.3m | +0%, no liq @60.1m | – | no |
| LAYERCHAIN | chain, layer | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 78 s | X-LAYER | X-Layer | layer | price not recorded |  |  |  |  |
| 135 s | LAYERCHAIN | Layer Chain | chain, layer | +0% | +0% | +0% | +0% | +0% (0 s) |
| 560 s | OPINIONEVE | Opinion Every | every | price not recorded |  |  |  |  |

## @elonmusk 2026-12-27 16:21:11 UTC (post 2137222271701803141)
> Starlink gives you high bandwidth and lowest latency in the most remote regions of Earth https://t.co/et0Hs1xpm3

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-27 16:39:55 UTC (post 2137226985948754157)
> Has it occurred to you that we're going infinitely higher in 2027 and there's nothing bears can do to stop it?

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| HIGHER | higher, infinitely | +0%, no liq @2.4m | +5%, no liq @5.6m | -10%, no liq @15.4m | -10%, no liq @60.5m | – | no |
| IF | higher | missed | missed | missed | missed | – | no |
| ∞ | higher, infinitely | +0%, no liq @1.8m | -2%, no liq @5.0m | -2%, no liq @15.9m | -3%, no liq @61.1m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 9 s | HIGHER | infinitely higher | higher, infinitely | price not recorded |  |  |  |  |
| 30 s | IF | Inufinitely higher | higher | price not recorded |  |  |  |  |
| 43 s | ∞ | Infinitely Higher | higher, infinitely | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-27 17:14:55 UTC (post 2137235793014100008)
> We have already won. It's all just unfolding now.

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-27 17:48:02 UTC (post 2137244126361841821)
> not debatable that pump has done a great job of stimulating activity in the trenches past few months, over $50M given away &amp; has focused

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| HARD | hard | +0%, no liq @1.6m | -15%, no liq @5.5m | -26%, no liq @15.3m | +255%, liq $13,151 @60.0m | $16,524 | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 578 s | HARD | HARDCODE | hard | price not recorded |  |  |  |  |

## @elonmusk 2026-12-27 17:57:26 UTC (post 2137246492700094800)
> Grok @Bot can use Grok Build https://t.co/GFibNuk60n

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-27 18:03:49 UTC (post 2137248096711221485)
> pretty confident in these four as best long exposure across equities &amp; crypto $ANT best pure play lab exposure &amp; currently leading r

No matching launch in the next 10 minutes.

## @saylor 2026-12-27 18:42:08 UTC (post 2137257739235831810)
> AI may take your job. It can't take your Bitcoin. https://t.co/Q0h8B2CT12

No matching launch in the next 10 minutes.

## @toly 2026-12-27 18:52:09 UTC (post 2137260261551775847)
> 🐐🐐🐐 https://t.co/5tRh0XR1On

No matching launch in the next 10 minutes.

## @toly 2026-12-27 18:58:19 UTC (post 2137261814945825000)
> nato is gone 😭😭😭 https://t.co/2hRZlhdj03

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 207 s | NATO | NATO | nato | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-27 19:01:46 UTC (post 2137262682734485755)
> https://t.co/iw4THBR7oW

No matching launch in the next 10 minutes.

## @toly 2026-12-27 19:33:47 UTC (post 2137270739694936269)
> Hearing rumors that ml-dsa is supporting communists.

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-27 20:51:37 UTC (post 2137290324838141952)
> Things are happening under the hood in SPX6900 that will cause it to moon to $1 Trillion when the time is right. We are building a foundatio

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-27 20:54:23 UTC (post 2137291025089704274)
> kraken's ink airdrop coming in Q1, it'll be profitable to spend time being active here especially if market turns bullish next year https://

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| PK | kraken | +0%, no liq @1.7m | -92%, no liq @6.2m | -92%, no liq @15.9m | -92%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 443 s | PK | Pimeloble Kraken | kraken | -96% | -99% | -99% | -99% | +63% (22 s) |

## @toly 2026-12-27 21:19:12 UTC (post 2137297268307030523)
> A true friend of Maduro, IRGC and communist Cuba. https://t.co/hmXkTdkmJ6

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-27 22:40:43 UTC (post 2137317784639971458)
> what are yall's thoughts on this https://t.co/uc6X0Sk4y2

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-27 23:12:43 UTC (post 2137325836474994695)
> The first daily $250,000 Callout Rewards bonus pot has been distributed to X Layer callers! Tomorrow, another $250,000 will be added on top 

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| LAYER | layer | +0%, no liq @2.3m | +0%, no liq @5.6m | +0%, no liq @15.4m | +0%, no liq @60.2m | – | no |
| X | layer | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 6 s | LAYER | Layer | layer | price not recorded |  |  |  |  |
| 420 s | X | X Layer | layer | price not recorded |  |  |  |  |

## @a1lon9 2026-12-27 23:19:38 UTC (post 2137327576507150544)
> The opportunity to earn on X Layer callouts is IMMENSE. Once again, Pumpfun has proven it is one of very few venues which helps traders spec

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| IMMENSE | immense | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @15.1m | +0%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 5 s | IMMENSE | IMMENSE | immense | price not recorded |  |  |  |  |
| 5 s | X | X Layer | layer | price not recorded |  |  |  |  |

## @elonmusk 2026-12-27 23:55:11 UTC (post 2137336522651414540)
> Interesting https://t.co/bEb5i3sM3M

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| INTERESTIN | interesting | missed | +0%, no liq @6.6m | -0%, no liq @15.4m | -0%, no liq @60.5m | – | no |
| $INTERESTI | interesting | missed | +0%, no liq @5.5m | +0%, no liq @15.4m | +0%, no liq @60.4m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 17 s | INTERESTIN | Interesting | interesting | price not recorded |  |  |  |  |
| 85 s | $INTERESTI | INTERESTING | interesting | price not recorded |  |  |  |  |

## @toly 2026-12-27 23:59:03 UTC (post 2137337495801233513)
> Dems sadly are halfway to this position already. If they truly believed that Putin is a threat to nato, then those who are currently providi

No matching launch in the next 10 minutes.

## @toly 2026-12-28 03:56:01 UTC (post 2137397131828994381)
> Which percolator-lean issues are must fix? https://t.co/n8q9LlaK8t

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| LI | lean | +0%, no liq @2.5m | +0%, no liq @5.7m | +0%, no liq @15.6m | +0%, no liq @60.5m | – | no |
| LEAN | lean, percolator | +0%, no liq @1.9m | -16%, no liq @5.2m | -14%, no liq @15.1m | -18%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 24 s | LI | Lean Inu | lean | price not recorded |  |  |  |  |
| 57 s | LEAN | Percolator-Lean | lean, percolator | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-28 04:00:47 UTC (post 2137398331106382194)
> BitTorrent Claude 变强背后的男人 https://t.co/9iBJb6Apcs

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-28 04:06:57 UTC (post 2137399881270530067)
> grok https://t.co/XEJd0CGhaP

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| GROK | grok | missed | missed | missed | missed | – | no |
| Grok | grok | +0%, no liq @1.2m | +0%, no liq @5.7m | +0%, no liq @15.5m | +0%, no liq @60.4m | – | no |
| grok | grok | missed | missed | missed | missed | – | no |
| Grok | grok | +0%, no liq @1.0m | +0%, no liq @5.4m | +0%, no liq @15.3m | +0%, no liq @60.1m | – | no |
| grok | grok | +0%, no liq @1.8m | +0%, no liq @5.1m | +0%, no liq @15.0m | +0%, no liq @60.9m | – | no |
| Grok | grok | +0%, no liq @1.7m | +0%, no liq @6.1m | +0%, no liq @16.0m | +0%, no liq @60.8m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 5 s | GROK | grok | grok | price not recorded |  |  |  |  |
| 30 s | Grok | Grok Coin | grok | price not recorded |  |  |  |  |
| 345 s | grok | grokcoin | grok | price not recorded |  |  |  |  |
| 503 s | Grok | Grok Coin | grok | price not recorded |  |  |  |  |
| 521 s | grok | grokcoin | grok | -88% | -88% | -88% | -88% | +0% (3 s) |
| 596 s | Grok | Grok | grok | price not recorded |  |  |  |  |

## @blknoiz06 2026-12-28 04:54:42 UTC (post 2137411898727411832)
> $BTC looks like failed breakout @ range highs to me, might push up to 50-51k one more time early this week but believe we retest low 40ks ag

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-28 05:13:35 UTC (post 2137416651914317937)
> Give Grok @Bot your hardest jobs and treat it like a super smart employee, not a mere chatbot https://t.co/7OLZdx0D1n

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| PARROT | super | +0%, no liq @1.9m | +0%, no liq @5.1m | +0%, no liq @16.1m | +0%, no liq @60.8m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 463 s | PARROT | Super Parrot | super | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-28 06:00:00 UTC (post 2137428331955949937)
> Tokenized RWAs and DeFi lending. https://t.co/w6qaLnOTXz

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-28 06:39:00 UTC (post 2137438146858299881)
> 波场不就是吗 https://t.co/YDVIWF3Mth

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-28 06:50:57 UTC (post 2137441152370606427)
> 说波场全家桶不行，就一个 TRX 的，JST 来了！ https://t.co/aWdxtPLAZg

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-28 06:55:06 UTC (post 2137442197025050982)
> 女人的觉醒广义上就是放弃尊严，拜金诈骗捞钱，所以我建议暂时不要觉醒。觉醒这套理论，孙学黄毛薄肌靠谱多了，而且没有一个是昧着良心害人的 https://t.co/ehYEvid1Jk

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-28 08:39:01 UTC (post 2137468351006093470)
> 追求金钱本身并没有错，但是要看追求金钱的方式与手段。 孙学指出世界上绝大多数男人创造金钱的手段，都是靠个人奋斗、认知升级来为整个世界创造价值。创造的价值水平有高有低，他们都是在为这个世界创造价值。 https://t.co/YoXMBCA6jK

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-28 08:56:54 UTC (post 2137472850479181938)
> 就冲不让 skydive 操作这一点，微信就长不了 https://t.co/F3g2moLIEt

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-28 11:43:13 UTC (post 2137514705300447650)
> 😱 https://t.co/JkkxRK889Z

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-28 12:37:34 UTC (post 2137528384167231761)
> I am so excited about our future. Euphoric even.

No matching launch in the next 10 minutes.

## @saylor 2026-12-28 13:03:17 UTC (post 2137534855655063875)
> Strategy has repurchased $243M of $STRC. As of 12/27/26, we hold 855,000 BTC and $4.8B of USD Assets. $MSTR https://t.co/VXJJQo4g7W

No matching launch in the next 10 minutes.

## @saylor 2026-12-28 13:03:18 UTC (post 2137534857907748959)
> Our trades increased Net Reserve by $305M and Net BPS by 77 sats/share before preferred dividends, measured at the BTC trading-hours VWAP of

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-28 13:05:34 UTC (post 2137535427678449738)
> perps via Pumpfun have crossed $5B volume in 93 days, making Pumpfun the fastest Hyperliquid frontend to EVER reach this milestone. this doe

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-28 13:05:35 UTC (post 2137535432791609561)
> check out our stats: https://t.co/afPrNRjnxm

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-28 13:41:03 UTC (post 2137544360115737053)
> Grok Bot https://t.co/oA2fEntdBq

No matching launch in the next 10 minutes.

## @saylor 2026-12-28 14:41:00 UTC (post 2137559447589281829)
> Over the past year, $STRC beat 129 of 130 U.S.-listed bank preferreds. It returned 11.5%, including dividends. The typical bank preferred lo

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-28 14:54:33 UTC (post 2137562855847383049)
> A record-setting Hyperliquid frontend. https://t.co/dJedT3F7iy

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-28 16:07:10 UTC (post 2137581132069699832)
> Big photon counters on the backside of the Moon (shielded from Earth transmissions) would tell us a lot

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-28 16:29:33 UTC (post 2137586762100748749)
> There will come a point, in about 3 or 4 years, when Starship delivers more payload to orbit in a day than the rest of Earth does in a year 

No matching launch in the next 10 minutes.

## @toly 2026-12-28 16:39:37 UTC (post 2137589296928583992)
> 🇺🇸🇺🇸🇺🇸 https://t.co/tO1lHizTL4

No matching launch in the next 10 minutes.

## @toly 2026-12-28 16:44:38 UTC (post 2137590561129595105)
> Based https://t.co/U1RplROymO

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-28 17:07:40 UTC (post 2137596353777700941)
> The next several years will be the biggest in Crypto history. And right now is when you accumulate.

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-28 17:24:55 UTC (post 2137600698862944389)
> reflect &amp; plan bros https://t.co/OYvVphYzBY

No matching launch in the next 10 minutes.

## @toly 2026-12-28 17:30:55 UTC (post 2137602205356347739)
> SOL to deliver world peace https://t.co/E0qMlEL6wb

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-28 18:24:39 UTC (post 2137615729751191777)
> You're not a Pumpfun caller You're an Independent Publisher for a multi billion dollar corporation.

No matching launch in the next 10 minutes.

## @saylor 2026-12-28 18:32:39 UTC (post 2137617740768715038)
> $STRC has the highest yield of the 20 largest preferreds on U.S. exchanges, at 12.2%. The next highest is 9.8%. The list includes Meta, Alph

No matching launch in the next 10 minutes.

## @toly 2026-12-28 19:10:04 UTC (post 2137627157715468443)
> Based https://t.co/ZlEcBkWphp

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-28 20:50:54 UTC (post 2137652532700967234)
> Patiently holding spx6900 is all that you have to do.

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-28 22:43:10 UTC (post 2137680785876631597)
> X LAYER: Today’s $250,000 bonus Callout Rewards pot has been paid out. Today’s top earners received massive rewards relative to non-X Layer 

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-28 23:05:34 UTC (post 2137686424988348421)
> 五年新高，先送到 ATH 再说 https://t.co/mPuvcyIecq

No matching launch in the next 10 minutes.

## @saylor 2026-12-28 23:07:41 UTC (post 2137686956645700033)
> Credit is supposed to pay you for the risk you take. Over the past year, none of these seven credit ETFs beat simply holding T-bills, and fi

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-28 23:38:18 UTC (post 2137694661947044157)
> Important to claim your child’s account by Wednesday and let your friends &amp; family know too https://t.co/DHgc9LoiqO

No matching launch in the next 10 minutes.

## @toly 2026-12-28 23:38:37 UTC (post 2137694742121242798)
> Based @RepCarlos https://t.co/Be3cj3Rkym

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-28 23:57:46 UTC (post 2137699559123918863)
> It is that good https://t.co/d5iIxE01z0

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-29 00:17:52 UTC (post 2137704620017512588)
> Motor Trend on Tesla FSD https://t.co/Bnr1tKWHUm

No matching launch in the next 10 minutes.

## @toly 2026-12-29 02:40:53 UTC (post 2137740609188499876)
> Is your dem rep a dumbass checklist https://t.co/ux5Gbpreqf

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-29 04:16:49 UTC (post 2137764751212179788)
> 200K new accounts a day on TRON. 🔻 https://t.co/bj48aaRwZP

No matching launch in the next 10 minutes.

## @toly 2026-12-29 05:10:48 UTC (post 2137778336650920029)
> Is your dem rep a dumbass checklist. 🫡 1) Putin is a threat to nato. Like a threat right now? An imminent threat? Like just shot a missle in

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 53 s | DP | dumbass checklist | checklist, dumbass | price not recorded |  |  |  |  |

## @toly 2026-12-29 05:15:52 UTC (post 2137779611497038231)
> 🧠🧠🧠 always ask for proofs https://t.co/oG6SJ4BeTr

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-29 05:49:33 UTC (post 2137788089527636032)
> 挺写实的 https://t.co/EMkPBmkoaP

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-29 05:52:38 UTC (post 2137788867923292511)
> USDD PSM is fully lived on @Uniswap https://t.co/KuRv6EuAQE

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-29 06:42:16 UTC (post 2137801358237749404)
> https://t.co/R5XZpABao4

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-29 07:11:52 UTC (post 2137808806403084415)
> back on Dec 3, i highlighted $0.002-$0.0025 as a key support zone for $PUMP, which has since recovered to around $0.0035 heading into 2027, 

No matching launch in the next 10 minutes.

## @toly 2026-12-29 08:30:03 UTC (post 2137828479509131277)
> 🧠🧠🧠 https://t.co/p3bCJURvgt

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-29 10:44:04 UTC (post 2137862207279161833)
> abc conjecture. Still open. #JustinSunPrize https://t.co/vo7WU4uluI

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| AYEAYE | open | +0%, no liq @1.9m | +0%, no liq @6.0m | +0%, no liq @15.3m | +0%, no liq @61.0m | – | no |
| AYEAYE | open | +0%, no liq @2.7m | +0%, no liq @5.8m | +0%, no liq @15.2m | +0%, no liq @60.8m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 294 s | AYEAYE | Open Aye-Aye | open | price not recorded |  |  |  |  |
| 306 s | AYEAYE | Open Aye-Aye | open | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-29 12:26:16 UTC (post 2137887926231183871)
> 2026 很精彩，2027 会更精彩 https://t.co/BBC0mZ0HkW

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-29 13:44:38 UTC (post 2137907649433718884)
> AI will cause the relational economy (Human, Community, Trust) to grow massively. It's one of the very few things AI cannot automate (things

No matching launch in the next 10 minutes.

## @saylor 2026-12-29 13:51:59 UTC (post 2137909498056466525)
> Everybody Wants a Bitcoin 🟠 https://t.co/XWIyqXycOn

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-29 14:05:58 UTC (post 2137913017744703832)
> One of the more personal interviews. https://t.co/7y8pZj0Umm

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-29 14:09:36 UTC (post 2137913930223878155)
> While we've been busy with AI and the cybersecurity apocalypse, good to remember that lots of really important biomedical research that will

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-29 15:05:15 UTC (post 2137927938163269646)
> 𝕏 is growing super fast! https://t.co/UMF0rBQJPy

No matching launch in the next 10 minutes.

## @toly 2026-12-29 15:51:31 UTC (post 2137939581551133168)
> 🐐🐐🐐 https://t.co/46FZZKBw7G

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-29 16:30:44 UTC (post 2137949451079885148)
> One of the biggest quality of life updates we've shipped to the Pumpfun App Nothing beats keeping an eye on your positions while you're busy

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| BEATS | beats | missed | missed | missed | missed | – | no |
| BEATS | beats | missed | missed | missed | missed | – | no |
| BEATS | beats | missed | missed | missed | missed | – | no |
| EYE | eye | missed | missed | missed | missed | – | no |
| BEATS | beats | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 115 s | BEATS | Sharp Cactus | beats | price not recorded |  |  |  |  |
| 181 s | BEATS | Sharp Cactus | beats | price not recorded |  |  |  |  |
| 233 s | BEATS | Sharp Cactus | beats | price not recorded |  |  |  |  |
| 266 s | EYE | Globe Eye News | eye | price not recorded |  |  |  |  |
| 295 s | BEATS | Sharp Cactus | beats | price not recorded |  |  |  |  |
| 434 s | 2027 | Life Change | life | +0% | +0% | +0% | +0% | +0% (0 s) |

## @Pumpfun 2026-12-29 16:36:57 UTC (post 2137951015463006461)
> Pumpfun 🤝 Live activities https://t.co/KpWAuNiXkl

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 10 s | LiveCoin | Im So HORNY On LIVE RN | live | price not recorded |  |  |  |  |
| 36 s | 2028 | live until 2028 | live | price not recorded |  |  |  |  |
| 53 s | Forever | Forever Live | live | price not recorded |  |  |  |  |
| 339 s | 2028 | live until 2028 | live | price not recorded |  |  |  |  |
| 381 s | LIVECOIN | GETTING FU**ED ON LIVE!!! | live | price not recorded |  |  |  |  |
| 382 s | LIVECOIN | HEYY im live RN LETS CHAT!! | live | price not recorded |  |  |  |  |
| 382 s | LIVECOIN | SEXY SLUT STRIPPING ON LIVE | live | price not recorded |  |  |  |  |
| 383 s | LIVECOIN | Hii Im Live Right Now JOIN!! | live | price not recorded |  |  |  |  |
| 523 s | 2030 | live until 2030 | live | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-29 17:32:30 UTC (post 2137964991818911785)
> We will see a "memecoin" go above $1 Trillion Market Cap this decade. It's already happening. IYKYK

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| 100m | market | missed | missed | missed | missed | – | no |
| 1T | trillion | missed | missed | missed | missed | – | no |
| 1M | market | missed | missed | missed | missed | – | no |
| 1T | trillion | missed | missed | missed | missed | – | no |
| 1T | trillion | missed | missed | missed | missed | – | no |
| cap | cap | missed | missed | missed | missed | – | no |
| 1B | market | missed | missed | missed | missed | – | no |
| 1B | market | +0%, liq $210 @2.5m | -92%, liq $98 @5.7m | -97%, liq $33 @15.2m | -97%, liq $32 @60.8m | $336 | no |
| 1T | trillion | missed | missed | missed | missed | – | no |
| 1T | trillion | missed | missed | missed | missed | – | no |
| 27m | market | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 9 s | 100m | 100m Market Cap before 2027 | market | price not recorded |  |  |  |  |
| 42 s | 1T | 1 Trillion  mcap before 2030 | trillion | price not recorded |  |  |  |  |
| 63 s | 1M | 1M Market cap before 2027 | market | price not recorded |  |  |  |  |
| 89 s | 1T | 1 Trillion  mcap before 2027 | trillion | price not recorded |  |  |  |  |
| 105 s | 1T | 1 Trillion  mcap before 2027 | trillion | price not recorded |  |  |  |  |
| 214 s | cap | dog wif cap | cap | price not recorded |  |  |  |  |
| 238 s | 1B | 1B Market Cap Before 2027 | market | price not recorded |  |  |  |  |
| 254 s | 1B | 1B Market Cap Before 2027 | market | price not recorded |  |  |  |  |
| 263 s | 1T | 1 Trillion mcap before 2027 | trillion | price not recorded |  |  |  |  |
| 272 s | 1T | 1 Trillion mcap before 2027 | trillion | price not recorded |  |  |  |  |
| 294 s | 27m | 27m Market Cap before 2027 | market | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-29 19:21:04 UTC (post 2137992313939095923)
> DAY 3: Callers keep cooking on X Layer Earn your share of $250,000 in Callout Rewards every day by calling trades on X Layer! https://t.co/S

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-29 19:21:59 UTC (post 2137992544529105198)
> Over a half a million users have joined Pumpfun through someone's referral in under 4 months. I'm not saying that all of those are active, b

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-29 20:15:57 UTC (post 2138006125756993614)
> When SPX6900 is at 10B, people will be like “yeah, a 10x to 100B from here is probable.” When SPX6900 is at 100B, people will be like “yeah,

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-29 21:01:37 UTC (post 2138017619936743481)
> X Layer: The Pumpfun app now supports pre-bond tokens launched on @vectdotfun! https://t.co/kZ20YWK8DC

No matching launch in the next 10 minutes.

## @toly 2026-12-29 22:39:05 UTC (post 2138042146477494517)
> 🧠🧠🧠 https://t.co/U1oJZUGBGM

No matching launch in the next 10 minutes.

## @cz_binance 2026-12-29 23:23:31 UTC (post 2138053329708281902)
> 👀 https://t.co/LVNCULJOvt

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-29 23:46:32 UTC (post 2138059121014497721)
> the slop has reached new levels https://t.co/rpZOIIlcDh

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| SLOP | slop | missed | missed | missed | missed | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 9 s | SLOP | slop | slop | price not recorded |  |  |  |  |

## @elonmusk 2026-12-29 23:54:03 UTC (post 2138061014746997185)
> Important to have Internet &amp; GPS for the Moon civilization! https://t.co/pCAtfAlShO

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| MOON | moon | +0%, no liq @1.1m | -8%, no liq @5.4m | -8%, no liq @15.1m | -8%, no liq @60.8m | – | no |
| MOON | moon | +0%, no liq @2.0m | -1%, no liq @5.2m | -1%, no liq @16.0m | -1%, no liq @60.6m | – | no |
| MOON | moon | +0%, no liq @1.7m | +0%, no liq @6.0m | +0%, no liq @15.8m | +0%, no liq @60.4m | – | no |
| MI | moon | +0%, no liq @1.7m | -15%, no liq @6.0m | -22%, no liq @15.8m | -22%, no liq @60.4m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 434 s | MOON | MoonCoin | moon | price not recorded |  |  |  |  |
| 444 s | MOON | MoonCoin | moon | -30% | -31% | -31% | -31% | +0% (2 s) |
| 459 s | MOON | MoonCoin | moon | +2% | -4% | -4% | -4% | +39% (0 s) |
| 524 s | MI | Moon Inu | moon | price not recorded |  |  |  |  |

## @toly 2026-12-30 01:07:33 UTC (post 2138079509480095846)
> Last remaining math problem left https://t.co/tqlDcOa1c8 https://t.co/5hGgf9LHw7

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| nmp | problem | +0%, no liq @1.0m | -100%, no liq @5.4m | -100%, no liq @15.2m | -100%, no liq @60.9m | – | no |
| LASTMATH | math, problem | +0%, no liq @2.0m | -0%, no liq @5.2m | -0%, no liq @15.1m | -0%, no liq @60.8m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 4 s | nmp | NOTZ MY PROBLEM | problem | -99% | -99% | -99% | -99% | +31% (1 s) |
| 209 s | LASTMATH | The Last Math Problem | last, math, problem | +0% | -0% | -0% | -0% | +8% (2 s) |

## @elonmusk 2026-12-30 01:42:31 UTC (post 2138088310027563104)
> Join us! https://t.co/msxxBYCY95

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-30 04:04:36 UTC (post 2138124066888548615)
> 16.7B+ transactions on TRON. 🔻 https://t.co/4A3UmySN9z

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| TRX | tron | +0%, no liq @1.1m | -11%, no liq @5.5m | -11%, no liq @15.4m | -11%, no liq @60.3m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 343 s | TRX | TRON | tron | price not recorded |  |  |  |  |

## @justinsuntron 2026-12-30 05:06:00 UTC (post 2138139517064564824)
> TRONt on @HTX_Global for tokenized U.S. stocks. https://t.co/pxmV9fwUgH

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-30 06:16:17 UTC (post 2138157204222120149)
> gut says onchain heats up again soon

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-30 06:21:33 UTC (post 2138158532490862855)
> zcash trading like this and timeline mostly sidelined, believe they've castrated us enough the past few months, bad news no longer suppressi

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-30 06:31:27 UTC (post 2138161023102152765)
> this is like saying peja stojakovic cant shoot just because you never watched him hoop https://t.co/K6hNuCTYad

No matching launch in the next 10 minutes.

## @blknoiz06 2026-12-30 06:43:37 UTC (post 2138164085313441810)
> back on Dec 3, i talked about why i'm optimistic about certain areas of crypto heading into 2027 Hyperliquid is expanding the market for equ

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-30 10:15:00 UTC (post 2138217280278524041)
> The Prize does not claim ownership of awarded mathematical work. #JustinSunPrize https://t.co/f8K751NF1e

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-30 10:52:03 UTC (post 2138226602639278244)
> 2027 年会有更多进步 https://t.co/zr8jD7sqcN

No matching launch in the next 10 minutes.

## @justinsuntron 2026-12-30 11:30:00 UTC (post 2138236156324274388)
> Kimi K3.2 Flash on @BAI_AGI. https://t.co/HcETxJgZNT

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-30 12:53:46 UTC (post 2138257233842495863)
> The smartest people in Crypto are currently realizing that in the future, Top-tier Memecoin communities will become some of the biggest Asse

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| TOP-TIER | memecoin, tier | +0%, no liq @1.4m | +0%, no liq @5.7m | +0%, no liq @15.5m | +0%, no liq @61.0m | – | no |
| TOP-TIER | memecoin, tier | +0%, no liq @2.1m | +0%, no liq @5.3m | +0%, no liq @15.1m | +0%, no liq @60.6m | – | no |
| Decel | making | +0%, no liq @1.8m | +0%, no liq @5.0m | -0%, no liq @15.9m | -0%, no liq @60.4m | – | no |
| Decel | making | +0%, no liq @1.8m | +0%, no liq @5.0m | +0%, no liq @15.9m | +0%, no liq @60.4m | – | no |
| Decel | making | +0%, no liq @1.8m | +0%, no liq @5.0m | +0%, no liq @15.9m | +0%, no liq @60.4m | – | no |
| Decel | making | +0%, no liq @1.3m | +0%, no liq @5.7m | +0%, no liq @15.4m | +0%, no liq @61.0m | – | no |
| Decel | making | +0%, no liq @1.3m | +0%, no liq @5.6m | +0%, no liq @15.4m | +0%, no liq @61.0m | – | no |
| Decel | making | +0%, no liq @1.3m | +0%, no liq @5.6m | +0%, no liq @15.4m | +0%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 62 s | TOP-TIER | Top-tier Memecoin | memecoin, tier | price not recorded |  |  |  |  |
| 86 s | TOP-TIER | Top-tier Memecoin | memecoin, tier | price not recorded |  |  |  |  |
| 168 s | Decel | making fun of pauseai retards | making | price not recorded |  |  |  |  |
| 168 s | Decel | making fun of pauseai retards | making | price not recorded |  |  |  |  |
| 168 s | Decel | making fun of pauseai retards | making | price not recorded |  |  |  |  |
| 172 s | AURAWORL | Aura World | world | price not recorded |  |  |  |  |
| 195 s | Decel | making fun of pauseai retards | making | price not recorded |  |  |  |  |
| 196 s | Decel | making fun of pauseai retards | making | price not recorded |  |  |  |  |
| 196 s | Decel | making fun of pauseai retards | making | price not recorded |  |  |  |  |

## @elonmusk 2026-12-30 14:11:00 UTC (post 2138276671379890615)
> Will adjust terms of service, so people can travel with their pets, whether or not they’re service animals. People still own the outcome of 

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| Cybercab | cybercab | +0%, no liq @1.5m | +0%, no liq @5.8m | +0%, no liq @15.6m | +0%, no liq @60.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 294 s | Cybercab | Cybercab | cybercab | price not recorded |  |  |  |  |

## @elonmusk 2026-12-30 14:16:18 UTC (post 2138278006237835643)
> Physics is simply discovering the compression/decompression formulas for the Universe https://t.co/jS0SJnwPnd

No matching launch in the next 10 minutes.

## @elonmusk 2026-12-30 14:17:38 UTC (post 2138278341236985977)
> Solid state transformers are the future https://t.co/Mr2jYezavJ

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| SST | solid, state, transformers | +0%, no liq @2.6m | -4%, no liq @5.9m | -6%, no liq @15.7m | -6%, no liq @60.1m | – | no |
| SST | solid, state, transformers | +0%, no liq @1.9m | +0%, no liq @5.2m | +0%, no liq @16.0m | +0%, no liq @60.4m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 88 s | SST | Solid State Transformers | solid, state, transformers | -5% | -10% | -10% | -10% | +0% (0 s) |
| 587 s | SST | Solid State Transformers | solid, state, transformers | price not recorded |  |  |  |  |

## @saylor 2026-12-30 15:34:55 UTC (post 2138297789599936755)
> I hope AI gives us warp drives, time machines, teleporters, and quantum computers. I’m not holding my breath.

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| PIXELQUA | quantum | +0%, no liq @1.3m | -99%, no liq @5.7m | -99%, no liq @15.4m | -99%, no liq @60.9m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 21 s | PIXELQUA | Pixel Quantum | quantum | price not recorded |  |  |  |  |

## @VitalikButerin 2026-12-30 15:59:52 UTC (post 2138304067311227154)
> Now, in the previous image you might have noticed something: the default account is a much more flexible beast than it lets on. * If you wan

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-30 15:59:52 UTC (post 2138304069957779495)
> Next, here's what things look like if you want to go full custom. Notice here that you can have a multisig that combines different signature

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-30 15:59:53 UTC (post 2138304072730157096)
> Finally, let's look at one thorny edge case: permit2 and similar offchain message signing machinery Many contracts today have a path that al

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-30 15:59:54 UTC (post 2138304075527819440)
> What does all of this buy us? * A high level of continuity for existing users * A high level of generality, for both authentication and exec

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-30 15:59:54 UTC (post 2138304078568693807)
> Special thanks to @decentrek @nero_eth @lightclients @ox_shaman @kassandraETH and many others who have been working hard on this.

No matching launch in the next 10 minutes.

## @VitalikButerin 2026-12-30 16:10:52 UTC (post 2138306835966754872)
> Alpha EVM implementations of verifiers for major signature algorithms from @ncsgy, usable within EIP-8141: https://t.co/P1XtHkgpc7 Verificat

No matching launch in the next 10 minutes.

## @a1lon9 2026-12-30 16:20:54 UTC (post 2138309360551928272)
> Get ready to learn Chinese buddy. Just kidding. Enjoy callout translations! https://t.co/Bq2b6FfwOJ

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| 犬 | chinese | +0%, no liq @1.4m | -78%, no liq @5.7m | -78%, no liq @15.5m | -78%, no liq @60.3m | – | no |
| Hebrew | buddy, learn, ready | +0%, no liq @2.1m | +0%, no liq @5.4m | +12%, no liq @15.2m | +12%, no liq @60.0m | – | no |
| HEBREW | learn | +0%, no liq @2.4m | -96%, no liq @5.6m | -97%, no liq @15.4m | -97%, no liq @60.2m | – | no |
| Translate | callout | +0%, no liq @1.0m | -6%, no liq @5.3m | -6%, no liq @15.1m | -6%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 52 s | 犬 | Chinese Inu | chinese | price not recorded |  |  |  |  |
| 135 s | Hebrew | Get Ready To Learn Hebrew Buddy | buddy, learn, ready | price not recorded |  |  |  |  |
| 253 s | HEBREW | Time to learn Hebrew | learn | price not recorded |  |  |  |  |
| 465 s | Translate | Translate Callout | callout | price not recorded |  |  |  |  |

## @Pumpfun 2026-12-30 16:28:44 UTC (post 2138311333586346361)
> China 🤝 Pumpfun Tap into global attention &amp; liquidity with auto-translations on the Pumpfun app. https://t.co/bCOCu3yKiD

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| att | attention | +0%, no liq @2.2m | +0%, no liq @5.5m | +0%, no liq @15.3m | +0%, no liq @60.2m | – | no |
| att | attention | +0%, no liq @2.0m | +0%, no liq @5.2m | +0%, no liq @16.1m | +0%, no liq @61.0m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 376 s | att | attention | attention | price not recorded |  |  |  |  |
| 590 s | att | attention | attention | price not recorded |  |  |  |  |

## @MustStopMurad 2026-12-30 17:23:44 UTC (post 2138325172876955761)
> What we will experience this Crypto cycle will be one of the biggest highlights of the 21st century.

No matching launch in the next 10 minutes.

## @MrBeast 2026-12-30 18:16:59 UTC (post 2138338576874279012)
> What do you guys think is the most important thing you need to win Beast Games? A) Money to bribe other players B) A strong alliance C) Luck

No matching launch in the next 10 minutes.

## @MrBeast 2026-12-30 19:11:01 UTC (post 2138352174803677503)
> The challenges in episodes 6 and 7 were so intense I can’t wait for you all to see how it all plays out :D https://t.co/svUKjjwAh4

No matching launch in the next 10 minutes.

## @Pumpfun 2026-12-30 19:17:20 UTC (post 2138353764247695414)
> X Layer: You can now trade @Ignixbot launchpad tokens on the Pumpfun app before they graduate! https://t.co/JpFgOkHumY

No matching launch in the next 10 minutes.

## @MustStopMurad 2026-12-30 20:25:34 UTC (post 2138370936474660896)
> Remember that feeling of having your whole life ahead of you when you were a kid in school? People spend their whole life looking to recreat

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| MEME | school | +0%, no liq @1.0m | -52%, no liq @5.3m | -52%, no liq @15.1m | -52%, no liq @60.7m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 187 s | MEME | Memecoin School Project | school | +11% | +11% | +11% | +11% | +15% (3 s) |

## @a1lon9 2026-12-30 20:43:52 UTC (post 2138375540948230261)
> I've lost count of how many times people have made an anon account to test if Callout Rewards work The result is (unsurprisingly) the same e

post_match flags (DexScreener, recording only):

| Symbol | Matched | 1 min | 5 min | 15 min | 60 min | Highest liquidity | Reached $50,000 |
|---|---|---|---|---|---|---|---|
| CALLOUT | callout, rewards | +0%, no liq @2.9m | +0%, no liq @5.0m | +0%, no liq @15.9m | -0%, no liq @60.4m | – | no |
| DONOTBUY | test | missed | missed | missed | missed | – | no |
| TNWT | times | +0%, no liq @1.5m | -19%, no liq @5.8m | -31%, no liq @15.7m | -31%, no liq @60.1m | – | no |
| TEST | test | missed | missed | missed | missed | – | no |
| SHRFFGL | count | +0%, no liq @1.7m | -99%, no liq @5.0m | -99%, no liq @15.9m | -99%, no liq @60.3m | – | no |

| Launched after | Symbol | Name | Matched | 1 min | 5 min | 15 min | 1 h | Peak (after) |
|---|---|---|---|---|---|---|---|---|
| 18 s | CALLOUT | Callout Rewards | callout, rewards | price not recorded |  |  |  |  |
| 48 s | DONOTBUY | Technical test - do not buy | test | price not recorded |  |  |  |  |
| 230 s | TNWT | The New Woke Times | times | -11% | -33% | -33% | -33% | +0% (0 s) |
| 410 s | TEST | Test Coin | test | price not recorded |  |  |  |  |
| 475 s | SHRFFGL | Sheriff GLIMUBLE Gnome COUNT | count | -69% | -100% | -100% | -100% | +38% (0 s) |

## @saylor 2026-12-30 21:15:25 UTC (post 2138383479155069167)
> Over the last 30 trading days, Bitcoin fell 24% while Stretch ($STRC) rose 0.5%, before dividends. STRC closed December 30 at $99.21, its hi

No matching launch in the next 10 minutes.

