"""What l3's paper trades would really cost: Jupiter swap quotes for the same trades.
RECORDING ONLY: no wallet, no key, no order. A quote is a price answer; without a wallet address
Jupiter returns no transaction, so there is nothing to sign or send. Nothing here is read by any
buy, sell, filter or exit, it is not a strategy idea, and l3's fills and results never change.

For every paper BUY of the version in [swap_quotes] (l3): a quote for the same dollars of SOL
into the token. For every paper SELL (partial ones too): a quote for the same share of the
QUOTED token amount back into SOL. Each is asked twice: at the decision, and again
delay_seconds (5) later. The two are separate chains: the slower sell sells what the slower buy
got (else, when that buy quote failed, the other's amount; such a trade is not "complete").

Never in the way: main_1min.py hands the trades over after every version's files are saved, and
each trade's quotes run in a background thread with a short timeout. No retry.

Source (developers.jup.ag, read 2026-12-31): GET https://api.jup.ag/swap/v2/order with inputMint,
outputMint and amount. No key (30 requests a minute keyless). "outAmount" already has Jupiter's
own fee (feeBps) and the pools' fees taken off. Without a wallet the signature, priority and
rent fees come back as 0, so they are ESTIMATED here, in columns of their own (est_*):
  base fee      0.000005 SOL per transaction (Solana's fee for one signature)
  priority fee  0.0005 SOL per transaction: an ASSUMPTION, not a measured number
The deposit for a new token account (about 0.002 SOL) comes back when the account is closed: not
counted.

When both quotes of a SELL find no route, it is asked again retry_delays_seconds (1 and 5
minutes) after the decision. "Sold late": a later quote had a route (a route that is back after
5 seconds counts too). "Never sold": none of the four had one. If the bot restarts while it
waits, the sale is "unknown": neither sold nor a loss (recover(), at the next start).

quotes.csv, one row per quote. status: "ok"; "no route" (Jupiter found no way to swap it);
"error" (timeout, rate limit, ...: says nothing about the token); "unknown" (see above; the row
of the quote that was never asked).
"""

import csv
import logging
import os
import re
import threading
import time
from collections import deque
from datetime import datetime, timezone

import requests

log = logging.getLogger("main_1min")

URL = "https://api.jup.ag/swap/v2/order"
HEADERS = {"User-Agent": "memecoin-screener/1.0 (read-only paper trading)"}
SOL = "So11111111111111111111111111111111111111112"
LAMPORTS = 10 ** 9
FILE = "quotes.csv"
COLUMNS = ["decided_utc", "quoted_utc", "token_address", "symbol", "side", "sell_reason",
           "fraction", "paper_price_usd", "paper_fill_price_usd", "delay_seconds",
           "actual_delay_seconds", "answer_ms", "status", "error", "in_amount", "out_amount",
           "sol_amount", "sol_usd", "usd_amount", "price_impact_pct", "router",
           "jupiter_fee_bps", "jupiter_fee_mint", "signature_fee_lamports",
           "priority_fee_lamports", "rent_fee_lamports", "est_base_fee_sol",
           "est_priority_fee_sol"]
NO_ROUTE = re.compile(r"no routes? found|could not find any route|failed to get quotes|"
                      r"not tradable", re.I)
NEARLY_UNSELLABLE = 0.10          # a sale quoted under 10% of its paper value


def _num(value):
    try:
        value = float(value)
    except (TypeError, ValueError):
        return None
    return value if value == value and abs(value) != float("inf") else None


def _iso(t):
    return datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%d %H:%M:%S")


def read_rows(folder):
    try:
        with open(os.path.join(folder, FILE), newline="") as fh:
            return list(csv.DictReader(fh))
    except OSError:
        return []


def buy_trade(pos):
    """What is needed about a paper buy (a position PaperTrader.buy returned)."""
    return {"side": "buy", "token": pos["address"], "symbol": pos["symbol"], "fraction": 1.0,
            "usd": pos["cost_usd"], "fill": pos["entry_price"],
            "price": pos.get("market_price_at_entry", pos["entry_price"]), "reason": ""}


def sell_trades(sells):
    """What is needed about the paper sells of one update(). One position can sell twice in the
    same minute (take profit, then the time exit): its newest sells, in their order."""
    done, out = {}, []
    for s in sells:
        done[id(s["position"])] = done.get(id(s["position"]), 0) + 1
    for s in sells:
        pos, left = s["position"], done[id(s["position"])]
        sale = pos["sells"][-left]
        done[id(pos)] = left - 1
        out.append({"side": "sell", "token": pos["address"], "symbol": pos["symbol"],
                    "fraction": sale["fraction"], "price": sale["price"], "fill": sale["price"],
                    "reason": sale["reason"]})
    return out


class QuoteRecorder:
    """submit(trades) returns at once and never raises; the quotes are written to
    <folder>/quotes.csv from background threads. sol_price: () -> SOL in dollars, or None."""

    def __init__(self, folder, c, sol_price, get=requests.get, clock=time.time,
                 mono=time.monotonic, sleep=time.sleep):
        self.folder, self.c, self.sol_price, self.get = folder, c, sol_price, get
        self.clock, self.mono, self.sleep = clock, mono, sleep
        self.lock = threading.Lock()
        self.asked = deque()              # when the last minute's requests were made

    def submit(self, trades):
        threads = []
        try:
            decided, mark = self.clock(), self.mono()
            for trade in trades:
                t = threading.Thread(target=self._quote, args=(trade, decided, mark),
                                     name="swap-quote", daemon=True)
                t.start()
                threads.append(t)
        except Exception:                 # recording only
            log.exception("swap quotes: not asked this time")
        return threads

    def _quote(self, trade, decided, mark):
        def ask(delay):
            try:
                wait = mark + delay - self.mono()
                if wait > 0:
                    self.sleep(wait)
                return self._one(trade, decided, mark, delay)
            except Exception:
                log.exception("swap quotes: a quote was lost")
        said = [ask(delay) for delay in (0, self.c.get("delay_seconds", 5))]
        if trade["side"] == "sell" and said == ["no route", "no route"]:
            for delay in self._retries():
                ask(delay)

    def _retries(self):
        return self.c.get("retry_delays_seconds", [60, 300])

    def recover(self):
        """At the bot's start: a sale without a route whose next quote was never asked (the bot
        stopped while it waited) gets one row "unknown" for that quote. Never raises."""
        try:
            sales = {}
            for r in read_rows(self.folder):
                if r["side"] == "sell":
                    key = (r["token_address"], r["decided_utc"], r["sell_reason"])
                    sales.setdefault(key, {})[r["delay_seconds"]] = r
            slower = str(self.c.get("delay_seconds", 5))
            for quotes in sales.values():
                said = {d: r["status"] for d, r in quotes.items()}
                if said.get("0") != "no route" or "ok" in said.values() \
                        or "unknown" in said.values() or said.get(slower) == "error":
                    continue
                missing = [d for d in (slower, *map(str, self._retries())) if d not in said]
                if missing:
                    row = {c: quotes["0"][c] for c in COLUMNS}
                    row.update(dict.fromkeys(("actual_delay_seconds", "answer_ms", "in_amount",
                                              "sol_usd"), ""),
                               quoted_utc=_iso(self.clock()), delay_seconds=missing[0],
                               status="unknown",
                               error="not asked again: the bot restarted while waiting (or the "
                                     "sale is older than the later quotes)")
                    self._save(row)
        except Exception:
            log.exception("swap quotes: unfinished sales not marked")

    def _bought(self, token, delay):
        """The quoted token amount (smallest units) of this token's buy: this chain's own, else
        the other chain's. None when neither buy quote worked."""
        with self.lock:
            rows = read_rows(self.folder)
        found = {r["delay_seconds"]: int(r["out_amount"]) for r in rows
                 if r["token_address"] == token and r["side"] == "buy" and r["status"] == "ok"}
        return found.get(str(delay)) or next(iter(found.values()), None)

    def _allowed(self):
        """Our own limit, under Jupiter's 30 a minute."""
        with self.lock:
            now = self.mono()
            while self.asked and now - self.asked[0] >= 60:
                self.asked.popleft()
            if len(self.asked) >= self.c.get("max_requests_per_minute", 24):
                return False
            self.asked.append(now)
            return True

    def _one(self, trade, decided, mark, delay):
        buy = trade["side"] == "buy"
        row = {c: "" for c in COLUMNS}
        row.update(decided_utc=_iso(decided), token_address=trade["token"],
                   symbol=trade["symbol"], side=trade["side"], sell_reason=trade["reason"],
                   fraction=f"{trade['fraction']:g}", paper_price_usd=f"{trade['price']:.10g}",
                   paper_fill_price_usd=f"{trade['fill']:.10g}", delay_seconds=str(delay),
                   est_base_fee_sol=f"{self.c.get('base_fee_sol', 0.000005):.9f}",
                   est_priority_fee_sol=f"{self.c.get('priority_fee_sol', 0.0005):.9f}",
                   status="error")
        try:
            sol = _num(self.sol_price())
        except Exception:
            sol = None
        amount = None
        if buy:
            amount = round(trade["usd"] / sol * LAMPORTS) if sol else None
            if not amount:
                row["error"] = "SOL price unknown"
        else:
            bought = self._bought(trade["token"], delay)
            amount = int(bought * trade["fraction"]) if bought else None
            if not amount:
                row["error"] = "no buy quote, so the token amount is unknown"
        if amount and not self._allowed():
            amount, row["error"] = None, "not asked: own limit per minute"
        started = self.mono()
        row["quoted_utc"] = _iso(self.clock())
        row["actual_delay_seconds"] = f"{started - mark:.2f}"
        if amount:
            row["in_amount"] = str(amount)
            pair = (SOL, trade["token"]) if buy else (trade["token"], SOL)
            self._ask(row, pair, amount, buy)
            row["answer_ms"] = f"{(self.mono() - started) * 1000:.0f}"
        lamports = _num(row["in_amount"] if buy else row["out_amount"])
        if sol:
            row["sol_usd"] = f"{sol:g}"
        if lamports is not None:
            row["sol_amount"] = f"{lamports / LAMPORTS:.9f}"
            if sol:
                row["usd_amount"] = f"{lamports / LAMPORTS * sol:.4f}"
        self._save(row)
        return row["status"]

    def _ask(self, row, pair, amount, buy):
        try:
            resp = self.get(URL, params={"inputMint": pair[0], "outputMint": pair[1],
                                         "amount": str(amount)},
                            headers=HEADERS, timeout=self.c.get("timeout_seconds", 4))
        except requests.Timeout:
            row["error"] = "timeout"
            return
        except Exception as exc:
            row["error"] = f"no answer: {type(exc).__name__}"
            return
        try:
            data = resp.json()
        except ValueError:
            data = None
        data = data if isinstance(data, dict) else {}
        said = str(data.get("error") or data.get("errorMessage") or "")[:120]
        if resp.status_code == 429:
            row["error"] = "rate limited (429)"
        elif NO_ROUTE.search(said):
            row.update(status="no route", error=said)
        elif resp.status_code != 200:
            row["error"] = f"HTTP {resp.status_code} {said}".strip()
        else:
            out = str(data.get("outAmount", ""))
            if not out.isdigit() or (buy and int(out) == 0):
                row["error"] = said or "no amount in the answer"
                return
            fields = {"router": "router", "jupiter_fee_bps": "feeBps",
                      "jupiter_fee_mint": "feeMint",
                      "signature_fee_lamports": "signatureFeeLamports",
                      "priority_fee_lamports": "prioritizationFeeLamports",
                      "rent_fee_lamports": "rentFeeLamports"}
            row.update({c: "" if data.get(k) is None else str(data[k])
                        for c, k in fields.items()})
            impact = _num(data.get("priceImpact"))
            row.update(status="ok", out_amount=out,
                       price_impact_pct="" if impact is None else f"{impact:.4f}")

    def _save(self, row):
        from screener.paper_trader import append_row
        with self.lock:
            os.makedirs(self.folder, exist_ok=True)
            append_row(os.path.join(self.folder, FILE), COLUMNS, [row[c] for c in COLUMNS])


# ---- reading it back: the daily comparison's line -----------------------------------------

def _fee(row, priority=None):
    """The estimated network fees of one transaction, in dollars (`priority`: SOL, instead of
    the row's own estimate)."""
    if priority is None:
        priority = _num(row["est_priority_fee_sol"]) or 0
    return ((_num(row["est_base_fee_sol"]) or 0) + priority) * (_num(row["sol_usd"]) or 0)


def _chain(buy, sells, delay, busy_sol=None):
    """One trade in one chain (the immediate or the slower quotes): None unless the buy and
    sells of the whole position are quoted "ok" with their own amounts."""
    b = buy.get(delay)
    if not b or b["status"] != "ok" or not _num(b["usd_amount"]) or not _num(b["paper_price_usd"]):
        return None
    paid, entry = _num(b["usd_amount"]), _num(b["paper_price_usd"])
    sold = got = move = 0.0
    fees, busy = _fee(b), _fee(b, busy_sol)
    for quotes in sells:
        s = quotes.get(delay)
        if not s or s["status"] != "ok" or _num(s["usd_amount"]) is None:
            return None
        share = _num(s["fraction"])
        if abs(int(s["in_amount"]) - int(int(b["out_amount"]) * share)) > 1:
            return None                              # it sold the other chain's amount
        sold += share
        got += _num(s["usd_amount"])
        fees += _fee(s)
        busy += _fee(s, busy_sol)
        move += share * _num(s["paper_price_usd"]) / entry
    if sold < 0.9999 or move <= 0:
        return None
    return {"pnl": got - paid, "pnl_fees": got - paid - fees,
            "cost": (1 - got / paid / move) * 100,
            "cost_fees": (1 - (got - fees) / paid / move) * 100,
            "cost_busy": (1 - (got - busy) / paid / move) * 100}


def _sale(quotes):
    """What became of one paper sell: ("sold", row), ("late", row): no route at the decision, but
    a later quote had one; ("never", None): all four quotes found no route; ("unknown", None):
    no route, and not asked again to the end (a restart, or an error); ("failed", None): the
    quote at the decision failed, which says nothing about the token."""
    first = quotes.get("0")
    if not first or first["status"] not in ("ok", "no route"):
        return "failed", None
    if first["status"] == "ok":
        return "sold", first
    for delay in sorted((d for d in quotes if d != "0"), key=float):
        if quotes[delay]["status"] == "ok":
            return "late", quotes[delay]
    asked = [r["status"] for r in quotes.values()]
    if len(asked) >= 4 and all(a == "no route" for a in asked):
        return "never", None
    if len(asked) == 2 and "error" in asked:
        return "failed", None             # the quote 5 s later failed: never tried again
    return "unknown", None


def _with_unsold(buy, sales):
    """One trade counted whatever happened to its sells: a late sale at its late quote, a sale
    that never found a route as $0. None when a part of it is unknown or not quoted. Fees: one
    transaction for the buy and one for every sale that had a quote."""
    b = buy.get("0")
    if not b or b["status"] != "ok" or not _num(b["usd_amount"]) or not _num(b["paper_price_usd"]):
        return None
    paid, bought = _num(b["usd_amount"]), int(b["out_amount"])
    got, sold, fees = 0.0, 0.0, _fee(b)
    for what, row, share in sales:
        if what not in ("sold", "late", "never") or not share:
            return None
        sold += share
        if what != "never":
            if _num(row["usd_amount"]) is None or not int(row["in_amount"] or 0):
                return None
            # (a later quote can be for the slower buy's amount: scaled to this buy's)
            got += _num(row["usd_amount"]) * int(bought * share) / int(row["in_amount"])
            fees += _fee(row)
    if sold < 0.9999:
        return None
    return {"pnl": got - paid, "pnl_fees": got - paid - fees}


def summary(folder, busy_sol=None):
    """The measured trades of quotes.csv. complete: quoted at every decision; slower: the same 5
    seconds later; all: complete ones plus those with a late or impossible sale; sold_late,
    never_sold, unknown, nearly: [(token, symbol)]; failed: quotes without an answer."""
    tokens, failed = {}, 0
    for r in read_rows(folder):
        t = tokens.setdefault(r["token_address"], {"symbol": r["symbol"], "buy": {}, "sells": {}})
        failed += r["status"] == "error"
        if r["side"] == "buy":
            t["buy"][r["delay_seconds"]] = r
        else:
            t["sells"].setdefault((r["decided_utc"], r["sell_reason"]), {})[r["delay_seconds"]] = r
    out = {"complete": {}, "slower": {}, "all": {}, "sold_late": [], "never_sold": [],
           "unknown": [], "nearly": [], "failed": failed, "trades": len(tokens)}
    for address, t in tokens.items():
        me, sells = (address, t["symbol"]), list(t["sells"].values())
        sales = [(*_sale(q), _num(next(iter(q.values()))["fraction"])) for q in sells]
        for what, key in (("late", "sold_late"), ("never", "never_sold"), ("unknown", "unknown")):
            if any(w == what for w, _, _ in sales):
                out[key].append(me)
        b = t["buy"].get("0")
        if b and b["status"] == "ok" and _num(b["usd_amount"]):
            for what, s, share in sales:
                if what in ("sold", "late") and _num(s["usd_amount"]) is not None:
                    value = (_num(b["usd_amount"]) * share
                             * _num(s["paper_price_usd"]) / _num(b["paper_price_usd"]))
                    if _num(s["usd_amount"]) < NEARLY_UNSELLABLE * value:
                        out["nearly"].append(me)
                        break
        now = _chain(t["buy"], sells, "0", busy_sol)
        if now:
            out["complete"][address] = now
            for d in set(t["buy"]) - {"0"}:
                late = _chain(t["buy"], sells, d)
                if late:
                    out["slower"][address] = late["cost"] - now["cost"]
        every = _with_unsold(t["buy"], sales)
        if every:
            out["all"][address] = every
    return out


def comparison_line(folder, name, assumed_pct, paper_pnl, c=None):
    """The daily comparison's one line. paper_pnl: {token address: the version's paper P&L}; c:
    config.toml's [swap_quotes]."""
    c = c or {}
    busy = c.get("busy_priority_fee_sol", 0.002)
    s = summary(folder, busy)
    head = (f"**{name} real trading cost** (Jupiter swap quotes for its paper trades; recording "
            "only, it changes no result): ")
    if not s["trades"]:
        return [head + "no quotes recorded yet.", ""]

    def names(found):
        return f"{len(found)}" + (f" ({', '.join(sym for _, sym in found[-5:])})" if found else "")

    def result(trades):
        return (f"${sum(x['pnl'] for x in trades.values()):+.2f} quoted, "
                f"${sum(x['pnl_fees'] for x in trades.values()):+.2f} with network fees, "
                f"${sum(paper_pnl.get(a, 0) for a in trades):+.2f} on paper")
    done, every = s["complete"], s["all"]
    n = len(done)
    text = f"{n} trade(s) with complete quotes"
    if n:
        def mean(key):
            return sum(x[key] for x in done.values()) / n
        text += (f"; average round-trip cost {mean('cost'):.1f}% quoted, "
                 f"{mean('cost_fees'):.1f}% with network fees ({c.get('priority_fee_sol', 0.0005):g}"
                 f" SOL priority fee per transaction), {mean('cost_busy'):.1f}% in a busy case "
                 f"({busy:g} SOL), against {assumed_pct:g}% assumed")
        if s["slower"]:
            text += (f"; quoted 5 s later {sum(s['slower'].values()) / len(s['slower']):+.1f} "
                     f"points ({len(s['slower'])} trade(s))")
        text += f"; result on those trades: {result(done)}"
    if every:
        text += (f"; result including late and never-sold tokens ({len(every)} trade(s), a late "
                 f"sale at its late quote, never sold as a full loss): {result(every)}")
    text += (f"; no route at first: sold late {names(s['sold_late'])}, never sold within 5 min "
             f"{names(s['never_sold'])}, unknown {names(s['unknown'])}")
    if s["unknown"]:
        text += " (a restart or an error while asking again; in neither result)"
    if s["nearly"]:
        text += f"; nearly unsellable (under 10% of the paper value): {names(s['nearly'])}"
    text += f"; {s['failed']} quote(s) failed"
    if n < 30:
        text += ". Under 30 trades: too few to judge"
    return [head + text.replace("|", "/") + ".", ""]
