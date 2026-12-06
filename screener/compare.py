"""Side-by-side results of the paper strategies, for one day and all time.

Reads each strategy's journal.csv and positions.json. Nothing here trades.
"""

import csv
import json
import os
from collections import defaultdict
from datetime import datetime, timezone

MARKER = "<!-- daily-comparison: {} -->"
# In the body for each strategy whose real-money checklist passes, so the
# first day it passes can be told from the earlier issues.
PASS_MARKER = "<!-- checklist-pass: {} -->"

# The real-money checklist: PASS needs all four.
MIN_CLOSED = 30           # closed trades
MIN_DAYS = 14             # different UTC days with trades


def _read(folder):
    rows, state = [], {"open_positions": []}
    journal = os.path.join(folder, "journal.csv")
    if os.path.exists(journal):
        with open(journal, newline="") as fh:
            rows = list(csv.DictReader(fh))
    positions = os.path.join(folder, "positions.json")
    if os.path.exists(positions):
        with open(positions) as fh:
            state = json.load(fh)
    # A version with a recorded start (positions.json "started_utc", the liquid l5 and l6) counts
    # only its trades from that moment on.
    started = state.get("started_utc")
    if started:
        begin = _when(started)
        rows = [r for r in rows if _when(r["time_utc"]) >= begin]
    return rows, state


def _when(text):
    """Journal times ('YYYY-MM-DD HH:MM:SS') and ISO times, as UTC datetimes."""
    when = datetime.fromisoformat(text.replace(" ", "T"))
    return when if when.tzinfo else when.replace(tzinfo=timezone.utc)


def strategy_stats(folder, cost_pct, day, entered=None):
    """Numbers for one strategy. `day` is 'YYYY-MM-DD' (UTC). `entered` is an
    optional (since, until) pair of datetimes (either can be None): only
    positions bought in that time are counted."""
    rows, state = _read(folder)
    if entered:
        since, until = entered

        def keep(when):
            return (since is None or when >= since) and (until is None or when < until)
        bought = {r["token_address"] for r in rows
                  if r["action"] == "BUY" and keep(_when(r["time_utc"]))}
        rows = [r for r in rows if r["token_address"] in bought]
        state = dict(state, open_positions=[p for p in state.get("open_positions", [])
                                            if keep(_when(p["entry_time"]))])
    open_now = {p["address"] for p in state.get("open_positions", [])}

    # A position = every SELL row for that token (rebuys are off by default).
    pnl, last_sell = defaultdict(float), {}
    for r in rows:
        if r["action"] == "SELL":
            pnl[r["token_address"]] += float(r["pnl_usd"])
            last_sell[r["token_address"]] = r["time_utc"]
    closed = {a: p for a, p in pnl.items() if a not in open_now}
    closed_today = {a: p for a, p in closed.items() if last_sell[a].startswith(day)}
    wins = [p for p in closed.values() if p > 0]
    losses = [p for p in closed.values() if p <= 0]

    unrealized = 0.0
    for pos in state.get("open_positions", []):
        left = pos["remaining_fraction"]
        value = pos["tokens"] * left * pos["last_price"]
        cost = pos["cost_usd"] * left
        unrealized += value - cost - cost * cost_pct / 100
    realized = sum(float(r["pnl_usd"]) for r in rows if r["action"] == "SELL")

    return {
        "buys_today": sum(1 for r in rows if r["action"] == "BUY" and r["time_utc"].startswith(day)),
        "closed_today": len(closed_today),
        "wins_today": sum(1 for p in closed_today.values() if p > 0),
        "losses_today": sum(1 for p in closed_today.values() if p <= 0),
        "realized_today": sum(float(r["pnl_usd"]) for r in rows
                              if r["action"] == "SELL" and r["time_utc"].startswith(day)),
        "closed": len(closed),
        "wins": len(wins),
        "win_rate": len(wins) / len(closed) * 100 if closed else None,
        "avg_win": sum(wins) / len(wins) if wins else None,
        "avg_loss": sum(losses) / len(losses) if losses else None,
        "best": max(closed.values()) if closed else None,
        "worst": min(closed.values()) if closed else None,
        "realized": realized,
        "open": len(open_now),
        "unrealized": unrealized,
        "total": realized + unrealized,
    }


def _usd(x):
    return "–" if x is None else f"${x:+.2f}"


def schedule_split(path):
    """(time of the latest schedule change, interval before, interval after)
    from data/schedule.json, or None if there hasn't been a change."""
    if not os.path.exists(path):
        return None
    with open(path) as fh:
        history = json.load(fh).get("history") or []
    if len(history) < 2:
        return None
    return _when(history[-1]["since"]), history[-2]["every_minutes"], history[-1]["every_minutes"]


def actual_intervals(schedule_path, count_runs, now):
    """The real average minutes between runs before and after the latest
    schedule change: the period's length divided by the number of runs
    started in it (scheduled by GitHub or started by the server's trigger).
    `count_runs(start, end)` asks GitHub."""
    if not os.path.exists(schedule_path):
        return {}
    with open(schedule_path) as fh:
        history = json.load(fh).get("history") or []
    if len(history) < 2:
        return {}
    spans = {"before": (_when(history[-2]["since"]), _when(history[-1]["since"])),
             "after": (_when(history[-1]["since"]), now)}
    out = {}
    for key, (start, end) in spans.items():
        n = count_runs(start, end)
        if n:
            out[key] = (end - start).total_seconds() / 60 / n
    return out


def schedule_lines(strategies, schedule_path, actual=None):
    """All-time results before and after the latest schedule change, per
    strategy, grouped by when each position was bought. `actual` holds the
    real average minutes between runs ("before"/"after"), when known."""
    split = schedule_split(schedule_path)
    if not split:
        return ["**Before / after the schedule change:** no change recorded yet."]
    when, before, after = split
    actual = actual or {}

    def label(every, key):
        real = actual.get(key)
        return (f"every {every:g} min (actually ~{real:.0f})" if real
                else f"every {every:g} min")

    cols = []
    for name, folder, cost in strategies:
        cols.append((f"{name}, {label(before, 'before')}",
                     strategy_stats(folder, cost, "", entered=(None, when))))
        cols.append((f"{name}, {label(after, 'after')}",
                     strategy_stats(folder, cost, "", entered=(when, None))))

    def row(label, fn):
        return f"| {label} | " + " | ".join(fn(s) for _, s in cols) + " |"

    def rate(s):
        return "–" if s["win_rate"] is None else f"{s['win_rate']:.0f}% ({s['wins']} of {s['closed']})"

    return [
        f"**Before / after the schedule change** (scheduled {label(before, 'before')} "
        f"until {when:%Y-%m-%d %H:%M} UTC, {label(after, 'after')} since; "
        + ("the real average time between runs comes from GitHub's run history; "
           if actual else "real intervals not checked (no GitHub token); ")
        + "positions grouped by when they were bought, all time)",
        "",
        "| | " + " | ".join(label for label, _ in cols) + " |",
        "|---|" + "---|" * len(cols),
        row("Paper buys", lambda s: str(s["closed"] + s["open"])),
        row("Positions closed", lambda s: str(s["closed"])),
        row("Win rate", rate),
        row("Average win / loss", lambda s: f"{_usd(s['avg_win'])} / {_usd(s['avg_loss'])}"),
        row("Realized P&L", lambda s: _usd(s["realized"])),
        row("Open positions (unrealized P&L)",
            lambda s: f"{s['open']} ({_usd(s['unrealized'])})"),
        row("**Total P&L**", lambda s: f"**{_usd(s['total'])}**"),
    ]


def helius_lines(folder, day, stopped=False):
    """Helius credit use of the convergence strategy, from its positions.json.
    stopped: it makes no new buys and uses Helius only to watch open positions."""
    path = os.path.join(folder, "positions.json")
    if not os.path.exists(path):
        return ["**Helius credits (convergence):** no data yet."]
    with open(path) as fh:
        state = json.load(fh)
    m = state.get("helius")
    if not m:
        return ["**Helius credits (convergence):** not used yet "
                "(is the HELIUS_API_KEY secret set?)."]
    pct = m["used"] / m["monthly"] * 100
    paused = state.get("paused_until")
    status = (f"**paused** until {paused[:10]} (would pass {m['pause_at_pct']:g}%)"
              if paused else "active")
    if stopped:
        status = ("**stopped** (no new buys: Helius is used only to watch the trigger wallets "
                  "of positions still open)")
    return [
        "**Helius credits (convergence)**",
        "",
        "| | |",
        "|---|---|",
        f"| Used on {day} | {m['by_day'].get(day, 0):,} |",
        f"| Used this cycle (since {m['cycle_start'][:10]}) | {m['used']:,} of "
        f"{m['monthly']:,} ({pct:.1f}%) |",
        f"| Pauses at | {m['cap']:,} ({m['pause_at_pct']:g}%) |",
        f"| Cycle resets | {m['cycle_end'][:10]} |",
        f"| Status | {status} |",
        f"| Wallets tracked | {len(state.get('tracked') or [])} |",
    ]


def slippage_lines(strategies):
    """Which strategies' paper buys pay extra over the market price (their
    positions.json "buy_slippage": the % and since when), for under the table."""
    groups = {}
    for name, folder, _ in strategies:
        path = os.path.join(folder, "positions.json")
        try:
            with open(path) as fh:
                slip = json.load(fh).get("buy_slippage")
        except (OSError, ValueError):
            slip = None
        if slip and slip.get("pct"):
            since = _when(slip["since"]).strftime("%Y-%m-%d %H:%M")
            groups.setdefault((slip["pct"], since), []).append(name)
    if not groups:
        return []
    parts = [f"+{pct:g}% for {', '.join(names)} (since {since} UTC)"
             for (pct, since), names in sorted(groups.items(), key=lambda g: g[0][1])]
    return [f"**Buy slippage:** paper buys pay extra over the market price, for a person's "
            f"reaction time: {'; '.join(parts)}. Their results include it from then on; "
            f"buys before that date were made at the market price.", ""]


def liquid_filter_lines(versions, day):
    """For the liquid versions with an entry filter of their own (l5): how many tokens that
    passed the liquidity trigger were bought, and how many were skipped by each condition (a
    token can fail several), for `day` and since the version started. `versions` is a list of
    (name, folder, {config key: value})."""
    lines = []
    for name, folder, entry in versions:
        try:
            with open(os.path.join(folder, "positions.json")) as fh:
                state = json.load(fh)
        except (OSError, ValueError):
            state = {}
        days = state.get("filter_skips") or {}
        started = state.get("started_utc")
        sentence = []

        def part(counts):
            def n(key):
                return counts.get(key, 0)
            conditions = []
            if "min_pool_age_minutes" in entry:
                conditions.append(f"pool age under {entry['min_pool_age_minutes']:g} min: "
                                  f"{n('failed_pool_age')} (no value: {n('missing_pool_age')})")
            if "max_price_change_5m_pct" in entry:
                conditions.append(f"5-minute price change above {entry['max_price_change_5m_pct']:g}%: "
                                  f"{n('failed_price_change_5m')} "
                                  f"(no value: {n('missing_price_change_5m')})")
            if "min_market_cap_usd" in entry:
                conditions.append(f"market cap under ${entry['min_market_cap_usd']:,.0f}: "
                                  f"{n('failed_market_cap')} (no value: {n('missing_market_cap')})")
            return (f"{n('considered')} token(s) reached the filter, {n('bought')} bought, "
                    f"{n('skipped')} skipped: " + "; ".join(conditions))
        total = {}
        for counts in days.values():
            for key, value in counts.items():
                total[key] = total.get(key, 0) + value
        sentence.append(f"{day}: " + part(days.get(day, {})))
        sentence.append("since the start: " + part(total))
        lines.append(f"**{name} entry filter** ("
                     + (f"started {_when(started).strftime('%Y-%m-%d %H:%M')} UTC, only trades from "
                        "then on are counted" if started else "not started yet")
                     + "; one token can fail several conditions): " + " | ".join(sentence))
    return lines + [""] if lines else []


def viral_lines(folder, day, stopped_versions=()):
    """Under the table, for the viral experiment: the tokens flagged by name_burst and by
    watchlist_match (a token can be both), how many of each reached the liquidity needed, and
    how many were bought, on `day` and since the start (its flags-YYYY-MM-DD.csv files). A
    line says which paper versions are stopped (no new buys) while the flagging goes on."""
    rows = []
    try:
        names = sorted(n for n in os.listdir(folder)
                       if n.startswith("flags-") and n.endswith(".csv"))
    except OSError:
        names = []
    for name in names:
        rows += _csv_rows(os.path.join(folder, name))
    note = ([f"**Viral paper buying stopped:** {', '.join(stopped_versions)} (no new buys; "
             "the flagging and recording keep running, and a flagged token is recorded but not "
             "bought).", ""] if stopped_versions else [])
    if not rows:
        return note + ["**Viral flags:** none recorded yet.", ""]

    def part(subset):
        out = []
        for key, label in (("by_name_burst", "name_burst"), ("by_watchlist", "watchlist_match")):
            mine = [r for r in subset if r.get(key) == "yes"]
            reached = sum(1 for r in mine if r.get("reached_liquidity_utc"))
            bought = sum(1 for r in mine if r.get("bought_utc"))
            out.append(f"{label} {len(mine)} (reached the liquidity {reached}, bought {bought})")
        bought = sum(1 for r in subset if r.get("bought_utc"))
        return "; ".join(out) + f"; bought in all {bought}"
    today = [r for r in rows if (r.get("flagged_utc") or "").startswith(day)]
    lines = [f"**Viral flags** (a token can be flagged both ways; a flag is checked for liquidity "
             f"for its watch hours after it was flagged): {day}: {part(today)} | since the start: "
             f"{part(rows)}", ""]
    try:
        with open(os.path.join(folder, "health.json")) as fh:
            dropped = json.load(fh).get("post_match_dropped_by_day") or {}
    except (OSError, ValueError):
        dropped = {}

    def matched(subset, drops):
        mine = [r for r in subset if r.get("by_post_match") == "yes"]
        reached = sum(1 for r in mine if r.get("reached_liquidity_utc"))
        top = max((float(r["max_liquidity_usd"]) for r in mine if r.get("max_liquidity_usd")),
                  default=None)
        return (f"{len(mine)} flagged ({len({r.get('post_id') for r in mine})} post(s)), "
                f"{reached} reached the liquidity, highest liquidity "
                + (f"${top:,.0f}" if top is not None else "none seen")
                + f"; {drops} dropped by the cap")
    if any(r.get("by_post_match") == "yes" for r in rows) or dropped:
        lines[-1:-1] = [f"**post_match flags** (recording only, never bought; launches whose name "
                        f"or symbol matched a word of an X post within 10 minutes of it): {day}: "
                        f"{matched(today, dropped.get(day, 0))} | since the start: "
                        f"{matched(rows, sum(dropped.values()))}"]
    return note + lines


def closed_trades(folder):
    """Each closed trade (a buy and its sells, after costs), oldest first:
    [{"symbol", "bought", "pnl"}]. A position still open isn't counted."""
    rows, state = _read(folder)
    open_now = {p["address"] for p in state.get("open_positions", [])}
    trades, current = [], {}
    for r in rows:
        address = r["token_address"]
        if r["action"] == "BUY":
            current[address] = {"symbol": r["symbol"], "bought": _when(r["time_utc"]),
                                "pnl": 0.0, "sells": 0, "address": address}
            trades.append(current[address])
        elif r["action"] == "SELL" and address in current:
            current[address]["pnl"] += float(r["pnl_usd"])
            current[address]["sells"] += 1
    return [t for t in trades if t["sells"]
            and not (t["address"] in open_now and current[t["address"]] is t)]


def checklist(strategies):
    """The real-money checklist for each running strategy (not stopped):
    [{"name", "closed", "days", "first", "last", "pnl", "without_1",
    "without_3", "passed", "missing"}]."""
    out = []
    for name, folder, _ in strategies:
        if name.endswith("(stopped)"):
            continue
        trades = closed_trades(folder)
        pnls = sorted((t["pnl"] for t in trades), reverse=True)
        days = sorted({t["bought"].date() for t in trades})
        row = {"name": name, "closed": len(trades), "days": len(days),
               "first": days[0] if days else None, "last": days[-1] if days else None,
               "pnl": sum(pnls),
               "without_1": sum(pnls[1:]) if pnls else None,
               "without_3": sum(pnls[3:]) if pnls else None}
        missing = []
        if row["closed"] < MIN_CLOSED:
            missing.append(f"{MIN_CLOSED - row['closed']} more closed trades")
        if row["pnl"] <= 0:
            missing.append("P&L after costs not above $0")
        if not pnls or row["without_1"] <= 0:
            missing.append("not above $0 without the best trade")
        if row["days"] < MIN_DAYS:
            missing.append(f"trades on {MIN_DAYS - row['days']} more days")
        row.update(passed=not missing, missing=missing)
        out.append(row)
    return out


TREND_LINES = ("trend", "trend + BTC filter")


def trend_section(folder, trend_cfg):
    """The "trend" forward test (data/trend, screener/trend.py): the two strategy
    lines with the same real-money gate as every strategy above (MIN_CLOSED
    closed trades, P&L after costs above 0, above 0 without the best trade,
    trades on MIN_DAYS different days) plus a line for buy and hold and each
    line's maximum fall from its peak. A line that has fallen more than
    kill_fall_pct from its peak shows FAIL KILL. Returns (markdown lines,
    names that pass)."""
    kill = float(trend_cfg.get("kill_fall_pct", 30))
    trades = _csv_rows(os.path.join(folder, "trades.csv"))
    equity = _csv_rows(os.path.join(folder, "equity.csv"))
    head = ["### Trend forward test (virtual 1,000 USDT, 18 large coins)"]
    if not equity:
        return head + ["No results yet: the first daily run is still to come.", ""], []
    first, last = equity[0], equity[-1]
    portfolio = float(trend_cfg.get("portfolio_usdt", 1000))
    falls = {"trend": float(last["trend_max_fall_pct"]),
             "trend + BTC filter": float(last["trend_btc_filter_max_fall_pct"]),
             "buy and hold": float(last["buy_hold_max_fall_pct"])}
    lines = head + [
        f"Started {first['date']}, latest day {last['date']}. Virtual money, daily closes, "
        f"PASS needs all four: {MIN_CLOSED}+ closed trades, profit after costs above 0, still "
        f"above 0 without the best trade, and trades on {MIN_DAYS}+ different days; a line "
        f"that fell more than {kill:g}% from its peak shows FAIL KILL. A PASS is a reason to "
        "look closer, not to trade.",
        "",
        "| Line | Closed trades | Wins | Profit after costs | Without the best trade | "
        "Different trade days | Max fall | Status |",
        "|---|---|---|---|---|---|---|---|"]
    passed = []
    for name in TREND_LINES:
        mine = [r for r in trades if r["line"] == name]
        pnls = sorted((float(r["pnl_usdt"]) for r in mine), reverse=True)
        days = len({r["entry_date"] for r in mine})
        total = sum(pnls)
        without = sum(pnls[1:]) if pnls else None
        missing = []
        if len(pnls) < MIN_CLOSED:
            missing.append(f"{MIN_CLOSED - len(pnls)} more closed trades")
        if total <= 0:
            missing.append("profit after costs not above 0")
        if not pnls or without <= 0:
            missing.append("not above 0 without the best trade")
        if days < MIN_DAYS:
            missing.append(f"trades on {MIN_DAYS - days} more days")
        if falls[name] > kill:
            status = f"**FAIL KILL** (fell {falls[name]:.1f}% from its peak)"
        elif missing:
            status = "not yet: " + "; ".join(missing)
        else:
            status = "**PASS**"
            passed.append(name)
        lines.append(f"| {name} | {len(pnls)} | {sum(1 for p in pnls if p > 0)} | "
                     f"{total:+.2f} USDT | {'–' if without is None else f'{without:+.2f} USDT'} | "
                     f"{days} | {falls[name]:.1f}% | {status} |")
    value = float(last["buy_hold"])
    bh = (f"**Buy and hold** (same 18 coins in equal parts from the start day): {value:.2f} USDT "
          f"({(value / portfolio - 1) * 100:+.1f}%), max fall {falls['buy and hold']:.1f}%"
          + (" (FAIL KILL level passed: this line is only the comparison)"
             if falls["buy and hold"] > kill else "") + ".")
    now = {n: float(last[c]) for n, c in (("trend", "trend"), ("trend + BTC filter", "trend_btc_filter"))}
    lines += ["", bh,
              "**Value now:** " + "; ".join(f"{n} {v:.2f} USDT ({(v / portfolio - 1) * 100:+.1f}%)"
                                            for n, v in now.items()) + ".",
              "**Max fall from peak:** " + "; ".join(f"{n} {f:.1f}%" for n, f in falls.items()) + ".",
              "_The 18 coins all still exist and are liquid today, so the history behind this rule "
              "flatters it (survivorship); fills are at the signal day's close, which no real order "
              "gets exactly._", ""]
    lines += [PASS_MARKER.format(n) for n in passed]
    return lines, passed


def _csv_rows(path):
    try:
        with open(path, newline="") as fh:
            return list(csv.DictReader(fh))
    except OSError:
        return []


def checklist_lines(strategies):
    rows = checklist(strategies)
    if not rows:
        return []
    lines = [
        "### Real-money checklist",
        f"PASS needs all four: {MIN_CLOSED}+ closed trades, P&L after costs above $0, "
        f"still above $0 without the best trade, and trades on {MIN_DAYS}+ different days. "
        "Paper results only: a PASS is a reason to look closer, not to trade.",
        "",
        "| Strategy | Closed trades | Days with trades (first – last) | P&L after costs "
        "| Without best 1 | Without best 3 | Status |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        length = (r["last"] - r["first"]).days + 1 if r["days"] else 0
        span = (f"{r['days']} ({r['first']:%m-%d} – {r['last']:%m-%d}, "
                f"{length} day{'s' if length != 1 else ''})" if r["days"] else "0")
        status = "**PASS**" if r["passed"] else "not yet: " + "; ".join(r["missing"])
        lines.append(f"| {r['name']} | {r['closed']} | {span} | {_usd(r['pnl'])} | "
                     f"{_usd(r['without_1']) if r['without_1'] is not None else '–'} | "
                     f"{_usd(r['without_3']) if r['without_3'] is not None else '–'} | "
                     f"{status} |")
    lines += [PASS_MARKER.format(r["name"]) for r in rows if r["passed"]]
    return lines + [""]


def report(strategies, day, extra=None, health=None, trend=None):
    """Markdown table. `strategies` is a list of (name, folder, round_trip_cost_pct).
    `extra` is more Markdown lines to add at the end, `health` lines to put
    at the top (see screener/health.py)."""
    stats = {name: strategy_stats(folder, cost, day) for name, folder, cost in strategies}
    names = list(stats)

    def row(label, fn):
        return f"| {label} | " + " | ".join(fn(stats[n]) for n in names) + " |"

    def rate(s):
        if s["win_rate"] is None:
            return "–"
        return f"{s['win_rate']:.0f}% ({s['wins']} of {s['closed']})"

    lines = [
        MARKER.format(day),
        f"## Paper strategy comparison: {day} (UTC)",
        "",
        *checklist_lines(strategies),
        *(trend or []),
        *(health or []),
        "| | " + " | ".join(names) + " |",
        "|---|" + "---|" * len(names),
        f"| **{day}** | " + " | ".join("" for _ in names) + " |",
        row("Paper buys", lambda s: str(s["buys_today"])),
        row("Positions closed", lambda s: str(s["closed_today"])),
        row("Wins / losses", lambda s: f"{s['wins_today']} / {s['losses_today']}"),
        row("Realized P&L", lambda s: _usd(s["realized_today"])),
        "| **All time** | " + " | ".join("" for _ in names) + " |",
        row("Positions closed", lambda s: str(s["closed"])),
        row("Win rate", rate),
        row("Average win / loss", lambda s: f"{_usd(s['avg_win'])} / {_usd(s['avg_loss'])}"),
        row("Best / worst trade", lambda s: f"{_usd(s['best'])} / {_usd(s['worst'])}"),
        row("Realized P&L", lambda s: _usd(s["realized"])),
        row("Open positions (unrealized P&L)",
            lambda s: f"{s['open']} ({_usd(s['unrealized'])})"),
        row("**Total P&L**", lambda s: f"**{_usd(s['total'])}**"),
        "",
        *slippage_lines(strategies),
    ]
    if extra:
        lines += list(extra) + [""]
    lines += [
        "_Paper trading only ($10 per pretend buy, $5 for convergence). Fees and "
        "slippage assumed per full "
        "trade: " + ", ".join(f"{n} {c:g}%" for n, _, c in strategies) + ". Unrealized "
        "P&L uses the last price the bot saw. A handful of trades says little; judge "
        "the strategies over weeks, not days._",
    ]
    return "\n".join(lines)
