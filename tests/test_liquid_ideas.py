"""Checks for the liquid paper versions added on 2026-12-06 as new ideas (config.toml, CLAUDE.md
"Testing new strategy ideas"): l7 "calm market", l8 "tighter stop", l9 "faster exit", l10 "best
setups" (1-hour volume at least $200,000, chosen on l3's past trades and fixed), l11 "no crash
days" (2026-12-11: no buy when Bitcoin's 24 h change is at or below -5%, fixed). Each is
an exact copy of l3 with exactly one change, trades forward from its own start and is one idea in
lab/results/history.csv. l3 itself never changes. Paper trading only.
Run with:  python -m unittest -v
"""

import csv
import io
import json
import os
import sys
import tempfile
import unittest
import unittest.mock
from datetime import timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import main_1min as m1  # noqa: E402
from screener.liquid import entry_filter_problems  # noqa: E402
from tests.test_liquid import (CFG, HERE, NOW, FilteredApi, buy_at, result, rows,  # noqa: E402
                               trader)

IDEAS = {"l7": {"min_btc_change_1h_pct": 0}, "l8": {"stop_loss_pct": 15},
         "l9": {"max_hold_minutes": 15}, "l10": {"min_volume_1h_usd": 200_000},
         "l11": {"above_btc_change_24h_pct": -5}}
SAME = ("name", "label", "folder", "track_start")       # what may differ besides the one change


def versions():
    return {v["name"]: v for v in CFG["liquid"]["versions"]}


class ConfigTests(unittest.TestCase):
    def test_l3_is_unchanged(self):
        l3 = versions()["l3"]
        self.assertEqual({k: v for k, v in l3.items() if k not in ("name", "label", "folder")},
                         {"take_profit_pct": 50, "take_profit_sell_fraction": 0.5,
                          "trailing_stop_pct": 15, "stop_loss_pct": 25, "max_hold_minutes": 30})

    def test_each_is_l3_with_exactly_one_change_and_its_own_start(self):
        v = versions()
        base = {k: x for k, x in v["l3"].items() if k not in SAME}
        for name, change in IDEAS.items():
            mine = {k: x for k, x in v[name].items() if k not in SAME}
            self.assertEqual(mine, {**base, **change}, name)
            self.assertIs(v[name]["track_start"], True, name)
            self.assertEqual(v[name]["folder"], f"main-1min/liquid/{name}")
            self.assertNotIn("stopped", v[name])
        lc = CFG["liquid"]
        self.assertEqual((lc["min_liquidity_usd"], lc["buy_slippage_pct"], lc["round_trip_cost_pct"],
                          CFG["paper_trading"]["buy_amount_usd"]), (50_000, 1.5, 3, 10))

    def test_each_is_one_idea_in_the_lab_counter(self):
        with open(os.path.join(HERE, "lab", "results", "history.csv"), newline="") as fh:
            history = list(csv.DictReader(fh))
        mine = {r["rule"]: r for r in history if r["source"] == "paper version"}
        for rule in ("liquid_l7_calm_market", "liquid_l8_tighter_stop", "liquid_l9_faster_exit",
                     "liquid_l10_best_setups", "liquid_l11_no_crash_days"):
            self.assertEqual(mine[rule]["ideas_added"], "1", rule)
        numbers = [int(r["idea_number"]) for r in history]
        self.assertEqual(sorted(int(mine[r]["idea_number"]) for r in mine),
                         list(range(10, 10 + len(mine))))        # after the 9 lab ideas
        self.assertEqual(max(numbers), 9 + len(mine))


class CalmMarketTests(unittest.TestCase):
    """l7: no buy when Bitcoin's last hour is below 0, or unknown."""

    def entry(self):
        return {"min_btc_change_1h_pct": 0.0}

    def test_the_condition(self):
        r = result()
        self.assertEqual(entry_filter_problems(r, NOW, self.entry(), {"btc_change_1h_pct": -0.01}),
                         [("btc_change_1h", "failed")])
        self.assertEqual(entry_filter_problems(r, NOW, self.entry(), {"btc_change_1h_pct": 0}), [])
        self.assertEqual(entry_filter_problems(r, NOW, self.entry(), {"btc_change_1h_pct": 1.2}), [])
        for market in (None, {}, {"btc_change_1h_pct": None}, {"btc_change_1h_pct": "x"}):
            self.assertEqual(entry_filter_problems(r, NOW, self.entry(), market),
                             [("btc_change_1h", "missing")], market)

    def run_bot(self, d, backdrop):
        with unittest.mock.patch.object(m1.PaperTrader, "backdrop", backdrop):
            m1.MainOneMinute(CFG, d, FilteredApi()).run_once(NOW, lambda *a: None)

    def state(self, d, name):
        with open(os.path.join(d, "main-1min", "liquid", name, "positions.json")) as fh:
            return json.load(fh)

    def test_a_falling_market_skips_l7_only_and_counts_why(self):
        with tempfile.TemporaryDirectory() as d:
            self.run_bot(d, lambda: {"btc_change_1h_pct": -0.4})
            l3 = rows(os.path.join(d, "main-1min", "liquid", "l3", "journal.csv"))
            self.assertTrue(l3)                                      # l3 bought as always
            self.assertEqual(rows(os.path.join(d, "main-1min", "liquid", "l7", "journal.csv")), [])
            day = self.state(d, "l7")["filter_skips"]["2026-10-04"]
            self.assertEqual((day["considered"], day["skipped"], day["failed_btc_change_1h"]),
                             (len(l3), len(l3), len(l3)))
            self.assertNotIn("bought", day)

    def test_an_unknown_market_skips_too(self):
        def broken():
            raise RuntimeError("Binance down")
        for backdrop in (lambda: {}, broken, None):
            with tempfile.TemporaryDirectory() as d:
                self.run_bot(d, backdrop)
                self.assertEqual(rows(os.path.join(d, "main-1min", "liquid", "l7", "journal.csv")),
                                 [])
                day = self.state(d, "l7")["filter_skips"]["2026-10-04"]
                self.assertEqual(day["missing_btc_change_1h"], day["considered"])

    def test_a_calm_market_buys_like_l3(self):
        with tempfile.TemporaryDirectory() as d:
            self.run_bot(d, lambda: {"btc_change_1h_pct": 0.3})
            l3 = rows(os.path.join(d, "main-1min", "liquid", "l3", "journal.csv"))
            l7 = rows(os.path.join(d, "main-1min", "liquid", "l7", "journal.csv"))
            self.assertEqual([(r["token_address"], r["price_usd"]) for r in l7],
                             [(r["token_address"], r["price_usd"]) for r in l3])
            self.assertEqual(self.state(d, "l7")["filter_skips"]["2026-10-04"]["bought"], len(l3))

    def test_the_filter_asks_the_backdrop_once_a_minute(self):
        calls = []
        real = m1.MainOneMinute._market

        def counted():
            calls.append(1)
            return real()
        with tempfile.TemporaryDirectory() as d, \
                unittest.mock.patch.object(m1.MainOneMinute, "_market", staticmethod(counted)):
            self.run_bot(d, lambda: {"btc_change_1h_pct": 0.3})
            bought = rows(os.path.join(d, "main-1min", "liquid", "l7", "journal.csv"))
        self.assertGreater(len(bought), 1)                   # several tokens, one ask
        self.assertEqual(len(calls), 1)

    def test_the_daily_comparison_and_the_health_row(self):
        import compare
        from screener.health import health_lines
        with tempfile.TemporaryDirectory() as d:
            self.run_bot(d, lambda: {"btc_change_1h_pct": -0.4})
            cfg = dict(CFG, files={"data_folder": d})
            with unittest.mock.patch.object(compare, "load_config", lambda: cfg), \
                    unittest.mock.patch.dict(os.environ, {"GITHUB_TOKEN": "", "GITHUB_REPOSITORY": ""}), \
                    unittest.mock.patch("sys.argv", ["compare.py", "--date", "2026-10-04"]), \
                    unittest.mock.patch("sys.stdout", io.StringIO()) as out:
                self.assertEqual(compare.main(), 0)
            health = "\n".join(health_lines(d, CFG, NOW + timedelta(minutes=2)))
        text = out.getvalue()
        self.assertIn("**main (1 min) liquid l7 entry filter** (started 2026-10-04 12:00 UTC", text)
        self.assertIn("Bitcoin's 1 h change below 0%:", text)
        self.assertNotIn("liquid l8 entry filter", text)
        self.assertIn("**main (1 min) liquid l10 entry filter**", text)
        self.assertIn("1-hour volume under $200,000:", text)
        self.assertIn("Bitcoin's 1 h change at least 0% (all needed, no missing value)", health)
        self.assertIn("1-hour volume at least $200,000 (all needed, no missing value)", health)
        for name in ("l7", "l8", "l9", "l10"):
            self.assertIn(f"| main (1 min) liquid {name}: server |", health)


class BestSetupsTests(unittest.TestCase):
    """l10: buys only when the token's 1-hour volume is at least $200,000 (fixed)."""

    def entry(self):
        return {"min_volume_1h_usd": 200_000.0}

    def with_volume(self, h1):
        r = result()
        if h1 is not ...:
            r.pair["volume"] = {"h1": h1}
        return r

    def test_the_condition(self):
        self.assertEqual(entry_filter_problems(self.with_volume(200_000), NOW, self.entry()), [])
        self.assertEqual(entry_filter_problems(self.with_volume("350000.5"), NOW, self.entry()), [])
        self.assertEqual(entry_filter_problems(self.with_volume(199_999.99), NOW, self.entry()),
                         [("volume_1h", "failed")])
        for missing in (..., None, "x"):
            self.assertEqual(entry_filter_problems(self.with_volume(missing), NOW, self.entry()),
                             [("volume_1h", "missing")], missing)

    def test_the_number_and_the_note_are_fixed_in_config(self):
        self.assertEqual(versions()["l10"]["min_volume_1h_usd"], 200_000)
        with open(os.path.join(HERE, "config.toml")) as fh:
            text = fh.read()
        note = text[text.index('# L10 "best setups"'):text.index('name = "l10"')]
        for words in ("519 single conditions", "309 closed trades up to 2026-12-06",
                      "rounded to\n# $200,000", "FIXED ON ITS START DAY", "never changes"):
            self.assertIn(words, note)

    def test_in_the_bot_only_l10_is_held_back_by_low_volume(self):
        class LowVolume(FilteredApi):
            def pairs_for_tokens(self, addresses):
                pairs = super().pairs_for_tokens(addresses)
                for i, p in enumerate(pairs):
                    p.setdefault("volume", {})["h1"] = 250_000 if i % 2 else 150_000
                return pairs
        with tempfile.TemporaryDirectory() as d, \
                unittest.mock.patch.object(m1.PaperTrader, "backdrop", lambda: {}):
            m1.MainOneMinute(CFG, d, LowVolume()).run_once(NOW, lambda *a: None)
            l3 = rows(os.path.join(d, "main-1min", "liquid", "l3", "entries.csv"))
            l10 = rows(os.path.join(d, "main-1min", "liquid", "l10", "entries.csv"))
            with open(os.path.join(d, "main-1min", "liquid", "l10", "positions.json")) as fh:
                day = json.load(fh)["filter_skips"]["2026-10-04"]
        self.assertTrue(l10 and len(l10) < len(l3))
        self.assertTrue(all(float(r["volume_1h_usd"]) >= 200_000 for r in l10))
        self.assertEqual(day["failed_volume_1h"], len(l3) - len(l10))
        self.assertEqual(day["bought"], len(l10))


class NoCrashDaysTests(unittest.TestCase):
    """l11: no buy when Bitcoin's last 24 hours are at or below -5%, or unknown (fixed level)."""

    entry = {"above_btc_change_24h_pct": -5.0}

    def test_the_condition_at_and_around_the_level(self):
        r = result()
        for value, expected in ((-5.0, [("btc_change_24h", "failed")]),       # AT -5: skipped
                                (-7.3, [("btc_change_24h", "failed")]),
                                (-4.99, []), (0, []), (3.2, [])):
            self.assertEqual(entry_filter_problems(r, NOW, self.entry,
                                                   {"btc_change_24h_pct": value}), expected, value)
        for market in (None, {}, {"btc_change_24h_pct": None},
                       {"btc_change_1h_pct": 1.0}):              # only the 1 h value: still missing
            self.assertEqual(entry_filter_problems(r, NOW, self.entry, market),
                             [("btc_change_24h", "missing")], market)

    def test_the_level_is_fixed_in_config_with_its_note(self):
        self.assertEqual(versions()["l11"]["above_btc_change_24h_pct"], -5)
        with open(os.path.join(HERE, "config.toml")) as fh:
            text = fh.read()
        note = text[text.index('# L11 "no crash days"'):text.index('name = "l11"')]
        for words in ("at or below -5%", "when that value is missing", "FIXED",
                      "never tuned after the start"):
            self.assertIn(words, note)

    def run_bot(self, d, backdrop):
        with unittest.mock.patch.object(m1.PaperTrader, "backdrop", backdrop):
            m1.MainOneMinute(CFG, d, FilteredApi()).run_once(NOW, lambda *a: None)
        with open(os.path.join(d, "main-1min", "liquid", "l11", "positions.json")) as fh:
            day = json.load(fh)["filter_skips"]["2026-10-04"]
        return (rows(os.path.join(d, "main-1min", "liquid", "l3", "journal.csv")),
                rows(os.path.join(d, "main-1min", "liquid", "l11", "journal.csv")), day)

    def test_a_crash_day_skips_l11_only_and_counts_why(self):
        with tempfile.TemporaryDirectory() as d:
            l3, l11, day = self.run_bot(d, lambda: {"btc_change_24h_pct": -5.0,
                                                    "btc_change_1h_pct": 0.2})
        self.assertTrue(l3)
        self.assertEqual(l11, [])
        self.assertEqual((day["considered"], day["skipped"], day["failed_btc_change_24h"]),
                         (len(l3), len(l3), len(l3)))

    def test_an_unknown_market_skips_too(self):
        with tempfile.TemporaryDirectory() as d:
            l3, l11, day = self.run_bot(d, lambda: {"btc_change_1h_pct": 0.2})
        self.assertEqual(l11, [])
        self.assertEqual(day["missing_btc_change_24h"], len(l3))

    def test_any_other_day_buys_like_l3(self):
        with tempfile.TemporaryDirectory() as d:
            l3, l11, day = self.run_bot(d, lambda: {"btc_change_24h_pct": -4.9})
        self.assertEqual([(r["token_address"], r["price_usd"]) for r in l11],
                         [(r["token_address"], r["price_usd"]) for r in l3])
        self.assertEqual(day["bought"], len(l3))

    def test_the_daily_comparison_and_the_health_row(self):
        import compare
        from screener.health import health_lines
        with tempfile.TemporaryDirectory() as d:
            self.run_bot(d, lambda: {"btc_change_24h_pct": -6.0})
            cfg = dict(CFG, files={"data_folder": d})
            with unittest.mock.patch.object(compare, "load_config", lambda: cfg), \
                    unittest.mock.patch.dict(os.environ, {"GITHUB_TOKEN": "", "GITHUB_REPOSITORY": ""}), \
                    unittest.mock.patch("sys.argv", ["compare.py", "--date", "2026-10-04"]), \
                    unittest.mock.patch("sys.stdout", io.StringIO()) as out:
                self.assertEqual(compare.main(), 0)
            health = "\n".join(health_lines(d, CFG, NOW + timedelta(minutes=2)))
        text = out.getvalue()
        header = next(x for x in text.splitlines() if x.startswith("| | main"))
        self.assertIn("| main (1 min) liquid l11 |", header)
        self.assertIn("**main (1 min) liquid l11 entry filter** (started 2026-10-04 12:00 UTC", text)
        self.assertIn("Bitcoin's 24 h change at or below -5%:", text)
        self.assertIn("| main (1 min) liquid l11: server |", health)
        self.assertIn("Bitcoin's 24 h change above -5% (all needed, no missing value)", health)


class ExitTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def go(self, t, price, minutes):
        return t.update({"TOKEN": price}, when=NOW + timedelta(minutes=minutes),
                        fetched_at=NOW + timedelta(minutes=minutes))

    def test_l8_stops_at_minus_15_where_l3_holds(self):
        l3, l8 = trader("l3", self.tmp.name), trader("l8", self.tmp.name + "/8")
        for t in (l3, l8):
            buy_at(t, 1.0)                                    # entry 1.015
        self.assertEqual(self.go(l8, 0.87, 1), [])            # -14.3%
        (sale,) = self.go(l8, 0.86, 2)                        # -15.3%
        self.assertIn("stop loss: down 15%", sale["reason"])
        self.assertEqual(self.go(l3, 0.86, 2), [])            # l3: -25% is far away
        (sale3,) = self.go(l3, 0.76, 3)
        self.assertIn("stop loss: down 25%", sale3["reason"])

    def test_l9_sells_after_15_minutes_where_l3_holds(self):
        l3, l9 = trader("l3", self.tmp.name), trader("l9", self.tmp.name + "/9")
        for t in (l3, l9):
            buy_at(t, 1.0)
        self.assertEqual(self.go(l9, 1.05, 14), [])
        (sale,) = self.go(l9, 1.05, 15)
        self.assertIn("time exit: 15 min held", sale["reason"])
        self.assertEqual(self.go(l3, 1.05, 15), [])
        (sale3,) = self.go(l3, 1.05, 30)
        self.assertIn("time exit: 30 min held", sale3["reason"])

    def test_l8_and_l9_keep_l3s_take_profit_and_trailing_stop(self):
        for name in ("l8", "l9"):
            t = trader(name, os.path.join(self.tmp.name, name))
            buy_at(t, 1.0)
            (half,) = self.go(t, 1.6, 1)
            self.assertIn("take profit", half["reason"])
            (rest,) = self.go(t, 1.6 * 0.84, 2)
            self.assertIn("trailing stop", rest["reason"])


if __name__ == "__main__":
    unittest.main()
