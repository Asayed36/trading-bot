"""The "liquid" paper strategy, run inside main (1 min) (main_1min.py, every minute).

ENTRY (the same trigger for every version, [liquid] in config.toml): when a token gets its
first check (the minute its row is written to candidates.csv) and its pool holds at least
min_liquidity_usd of liquidity (DexScreener, the candidates.csv column liquidity_usd), each
version opens one paper buy of the [paper_trading] buy amount at the first-check price plus
buy_slippage_pct. Nothing else is checked: not main's filters, not RugCheck. A token with
no price or no liquidity value is skipped; a version never buys the same token twice.
A version can add an entry filter of its own (l5: min_pool_age_minutes,
max_price_change_5m_pct, min_market_cap_usd, read from the same DexScreener pair as the
candidates.csv columns pool_age_minutes, price_change_5m_pct, market_cap_usd; l7:
min_btc_change_1h_pct, Bitcoin's change over the last hour from the market backdrop, the
candidates.csv column btc_change_1h_pct; l11: above_btc_change_24h_pct, Bitcoin's change over
the last 24 hours from the same backdrop, the column btc_change_24h_pct; l10: min_volume_1h_usd, the token's trading volume over
the last hour, the candidates.csv and entries.csv column volume_1h_usd): it buys only when ALL of its conditions hold at that
moment, and not when a value is missing. How many
tokens each condition skipped is kept in the version's positions.json ("filter_skips", per
UTC day). A version with track_start = true keeps its start time ("started_utc") in
positions.json; the daily comparison counts only trades from that moment on.

EXITS (checked every minute, with the same prices main (1 min) reads for its open
positions), per version ([[liquid.versions]]): optionally sell part at +take_profit_pct,
then the rest when the price falls trailing_stop_pct below its peak SINCE that sale;
optionally a stop loss at -stop_loss_pct from the buy price; and everything
max_hold_minutes after the buy. Costs: round_trip_cost_pct over the whole trade, plus the
buy slippage.

PAPER TRADING ONLY: nothing here touches a wallet, a key or a real order.
"""

import os
from datetime import datetime

from screener.filters import to_float
from screener.paper_trader import _iso
from screener.token_record import pair_facts

PRICE_KEYS = ("take_profit_pct", "take_profit_sell_fraction", "trailing_stop_pct",
              "stop_loss_pct", "max_hold_minutes")
# A version's own entry filter: config key -> (the value's name, how a failure reads in the daily
# comparison). min_* fails below the number, max_* above it, above_* at or below it; a missing
# value always fails.
ENTRY = {
    "min_pool_age_minutes": ("pool_age", "pool age under {:g} min"),
    "max_price_change_5m_pct": ("price_change_5m", "5-minute price change above {:g}%"),
    "min_market_cap_usd": ("market_cap", "market cap under ${:,.0f}"),
    "min_btc_change_1h_pct": ("btc_change_1h", "Bitcoin's 1 h change below {:g}%"),
    "min_volume_1h_usd": ("volume_1h", "1-hour volume under ${:,.0f}"),
    "above_btc_change_24h_pct": ("btc_change_24h", "Bitcoin's 24 h change at or below {:g}%"),
}
# The conditions read from the market backdrop (screener/backdrop.py) rather than the token's pair.
MARKET_KEYS = ("min_btc_change_1h_pct", "above_btc_change_24h_pct")
ENTRY_KEYS = tuple(ENTRY)


class LiquidTrader:
    """Mixed into SafeTrader (main_1min.py) so a version saves exactly like the others.
    Only the exit rules and the buy's journal reason differ from main's PaperTrader."""

    buy_reason = "first check with enough liquidity"

    def update(self, prices, when=None, source=None, fetched_at=None):
        """Check every open position against this version's exits. Same arguments and
        result as PaperTrader.update."""
        from screener.paper_trader import now_utc
        when = when or now_utc()
        c = self.cfg
        sells = []
        for pos in list(self.open_positions):
            price = prices.get(pos["address"])
            if not price:
                continue                       # no price this run; try again next minute
            pos["last_price"] = price
            got = fetched_at.get(pos["address"]) if isinstance(fetched_at, dict) else fetched_at
            pos["last_price_source"] = source or self.price_source
            pos["last_price_time"] = _iso(got or when)
            pos["peak_price"] = max(pos["peak_price"], price)
            change_pct = (price / pos["entry_price"] - 1) * 100

            take = c.get("take_profit_pct")
            if take is not None and not pos["took_profit"] and change_pct >= take:
                pos["took_profit"] = True
                pos["peak_since_sale"] = price         # the trailing peak starts here
                sells.append(self._sell(pos, c["take_profit_sell_fraction"], price,
                                        f"take profit: up {change_pct:.0f}%", when))
            elif pos["took_profit"]:
                pos["peak_since_sale"] = max(pos.get("peak_since_sale", price), price)

            if pos["remaining_fraction"] > 0:
                reason = self.close_reason(pos, change_pct, price, when)
                if reason:
                    sells.append(self._sell(pos, pos["remaining_fraction"], price, reason, when))
            if pos["remaining_fraction"] <= 0:
                self.open_positions.remove(pos)
        return sells

    def close_reason(self, pos, change_pct, price, when):
        """Why to sell everything that's left, or None to keep holding."""
        c = self.cfg
        stop = c.get("stop_loss_pct")
        if stop is not None and change_pct <= -stop:
            return f"stop loss: down {-change_pct:.0f}% from entry"
        trail = c.get("trailing_stop_pct")
        if trail is not None and pos["took_profit"]:
            from_peak = (price / pos["peak_since_sale"] - 1) * 100
            if from_peak <= -trail:
                return f"trailing stop: down {-from_peak:.0f}% from the peak since the sale"
        minutes = (when - datetime.fromisoformat(pos["entry_time"])).total_seconds() / 60
        if minutes >= c["max_hold_minutes"]:
            return f"time exit: {minutes:.0f} min held ({change_pct:+.1f}%)"
        return None


class LiquidVersion:
    """One version ([[liquid.versions]]): its numbers and its own files."""

    def __init__(self, section, v, data_folder, buy_amount_usd):
        self.name = v["name"]
        self.label = v.get("label") or f"main (1 min) liquid {self.name}"
        self.folder = os.path.join(data_folder, v["folder"])
        self.stopped = bool(v.get("stopped"))
        # The settings a trader reads: the shared costs and buy amount plus this
        # version's exits.
        self.cfg = {"buy_amount_usd": buy_amount_usd,
                    "buy_slippage_pct": section["buy_slippage_pct"],
                    "round_trip_cost_pct": section["round_trip_cost_pct"],
                    "allow_rebuy": False,
                    **{k: v[k] for k in PRICE_KEYS if v.get(k) is not None}}
        if self.cfg.get("take_profit_pct") is not None and \
                self.cfg.get("take_profit_sell_fraction") is None:
            raise ValueError(f"liquid version {self.name}: take_profit_pct needs "
                             "take_profit_sell_fraction")
        if self.cfg.get("max_hold_minutes") is None:
            raise ValueError(f"liquid version {self.name}: max_hold_minutes is required")
        # An optional entry filter of its own (all of its conditions must hold), and whether
        # to keep this version's start time in its positions.json.
        self.entry = {k: float(v[k]) for k in ENTRY_KEYS if v.get(k) is not None}
        self.needs_market = any(k in self.entry for k in MARKET_KEYS)
        self.track_start = bool(v.get("track_start"))


def entry_problem(result, now, min_liquidity_usd):
    """None when a token's first check qualifies for the liquid buy, else why not."""
    if not result.price or result.price <= 0:
        return "no price"
    liquidity = pair_facts(result.pair, now)["liquidity_usd"]
    if liquidity is None:
        return "no liquidity value"
    if liquidity < min_liquidity_usd:
        return f"liquidity ${liquidity:,.0f} below ${min_liquidity_usd:,.0f}"
    return None


def entry_filter_problems(result, now, entry, market=None):
    """What stops a version's own entry filter (ENTRY: [[liquid.versions]]
    min_pool_age_minutes, max_price_change_5m_pct, min_market_cap_usd, min_btc_change_1h_pct,
    min_volume_1h_usd)
    from buying this token at its first check: a list of (condition, "failed" or "missing"),
    empty when every condition holds. A value that is missing is never bought. The values are
    the candidates.csv columns pool_age_minutes, price_change_5m_pct, market_cap_usd and
    volume_1h_usd (from the token's DexScreener pair) and btc_change_1h_pct (`market`: the market backdrop's
    answer at this check, screener/backdrop.py)."""
    facts = pair_facts(result.pair, now)
    change = to_float(((result.pair or {}).get("priceChange") or {}).get("m5"))
    values = {"pool_age": facts["pool_age_minutes"], "price_change_5m": change,
              "market_cap": facts["market_cap_usd"],
              "btc_change_1h": to_float((market or {}).get("btc_change_1h_pct")),
              "btc_change_24h": to_float((market or {}).get("btc_change_24h_pct")),
              "volume_1h": to_float(((result.pair or {}).get("volume") or {}).get("h1"))}
    problems = []
    for key, (name, _) in ENTRY.items():
        if key not in entry:
            continue
        value = values[name]
        if value is None:
            problems.append((name, "missing"))
        elif key.startswith("min_") and value < entry[key]:
            problems.append((name, "failed"))
        elif key.startswith("max_") and value > entry[key]:
            problems.append((name, "failed"))
        elif key.startswith("above_") and value <= entry[key]:
            problems.append((name, "failed"))
    return problems


def count_entry(state, when, problems, bought):
    """Add one token that reached a version's entry filter to its positions.json
    "filter_skips" (per UTC day): considered, bought, skipped by at least one condition,
    and for each condition how many tokens failed it or had no value for it (a token can
    be counted under several conditions)."""
    day = state.setdefault("filter_skips", {}).setdefault(when.strftime("%Y-%m-%d"), {})
    day["considered"] = day.get("considered", 0) + 1
    if bought:
        day["bought"] = day.get("bought", 0) + 1
    if problems:
        day["skipped"] = day.get("skipped", 0) + 1
    for name, kind in problems:
        key = f"{kind}_{name}"
        day[key] = day.get(key, 0) + 1
