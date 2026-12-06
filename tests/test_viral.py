"""Checks for the "viral trigger" paper experiment (screener/viral.py, run inside the launch
recorder by launch_record_bot.py): the name memory, the watchlist, the flags, the liquidity
checks, v1's buys and exits, the files and the reports. Fake time and fake answers only:
nothing here touches the network or a wallet."""

import asyncio
import copy
import csv
import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import launch_bot  # noqa: E402
import launch_record_bot as lrb  # noqa: E402
from screener import pumpfeed as pf  # noqa: E402
from screener import viral as vr  # noqa: E402
from screener.launch_record import LaunchRecorder  # noqa: E402
from screener.settings import HERE, load_config  # noqa: E402
from tests import running  # noqa: E402
from tests.test_launch_record import create_line, key  # noqa: E402

# v1 is stopped in config.toml (2026-12-06): the tests of its buying rules run it again; the
# stopping itself is tested with the real config (StoppedTests).
CFG = running(load_config())
REAL = load_config()
T0 = 1_800_000_000          # 2027-01-15 08:00:00 UTC
DAY = 86400
MIN = 60


def rows(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


def pair(mint, liquidity=60_000, price="0.001", dex="pumpswap"):
    return {"baseToken": {"address": mint, "symbol": "X"}, "pairAddress": f"POOL-{mint}",
            "dexId": dex, "priceUsd": price, "liquidity": {"usd": liquidity},
            "pairCreatedAt": (T0 - DAY) * 1000}


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.d = self.tmp.name
        self.now = [T0]

    def viral(self, cfg=None, history=True):
        """A Viral at T0. history=True: its name memory counts as 2 days old (the
        first-of-name rule is known); False: it has just started."""
        v = vr.Viral(cfg or CFG, self.d, lambda: self.now[0])
        if history:
            v.memory.since = T0 - 2 * DAY
        return v

    def folder(self, *parts):
        return os.path.join(self.d, "viral", *parts)

    def flags(self):
        out = []
        for name in sorted(os.listdir(self.folder())):
            if name.startswith("flags-"):
                out += rows(self.folder(name))
        return {r["token_address"]: r for r in out}


class NormalizeTests(unittest.TestCase):
    def test_symbol_key(self):
        self.assertEqual(vr.symbol_key("$Trump "), "trump")
        self.assertEqual(vr.symbol_key("TRUMP"), "trump")
        self.assertEqual(vr.symbol_key("Tr-U_mp!"), "trump")
        self.assertEqual(vr.symbol_key("ＴＲＵＭＰ"), "trump")           # full-width letters
        self.assertEqual(vr.symbol_key("🚀"), "")

    def test_words(self):
        self.assertEqual(vr.words("Donald Trump's Cat"), ["donald", "trump", "s", "cat"])
        self.assertEqual(vr.words("snake_case-name"), ["snake", "case", "name"])


class WatchlistTests(unittest.TestCase):
    def setUp(self):
        self.w = vr.Watchlist(CFG["viral"]["watchlist"])

    def name(self, name, symbol="ZZZ"):
        entry = self.w.match(name, symbol)
        return entry and entry["name"]

    def test_symbol_and_name_matches(self):
        self.assertEqual(self.name("whatever", "$TRUMP"), "Donald Trump")
        self.assertEqual(self.name("Trump Cat"), "Donald Trump")
        self.assertEqual(self.name("Donald Trump Coin"), "Donald Trump")
        self.assertEqual(self.name("baby elon"), "Elon Musk")
        self.assertEqual(self.name("Mr Beast token"), "MrBeast")
        self.assertEqual(self.name("x", "MRBEAST"), "MrBeast")
        self.assertEqual(self.w.match("Tesla Dog", "TDOG")["category"], "brand")

    def test_no_match_inside_another_word(self):
        self.assertIsNone(self.name("Strumpet"))
        self.assertIsNone(self.name("Trumpet", "TRUMPET"))
        self.assertIsNone(self.name("Elongated Muskrat", "LONG"))
        self.assertIsNone(self.name("Just Frog", "FROG"))

    def test_a_term_needs_three_letters(self):
        with self.assertRaises(ValueError):
            vr.Watchlist([{"name": "CZ", "category": "crypto", "terms": ["cz"]}])

    def test_the_configured_watchlist(self):
        entries = CFG["viral"]["watchlist"]
        self.assertTrue(45 <= len(entries) <= 55, len(entries))
        self.assertEqual({e["category"] for e in entries},
                         {"politician", "celebrity", "crypto", "brand"})
        self.assertEqual(len({e["name"] for e in entries}), len(entries))


class NameMemoryTests(unittest.TestCase):
    def memory(self, since=T0 - 2 * DAY):
        return vr.NameMemory(30 * MIN, 24 * 3600, 10, since)

    def test_previous_30_minutes_and_first_of_name(self):
        m = self.memory()
        self.assertEqual(m.observe("frog", "a", "FROG", "Frog", T0)[:2], (0, "yes"))
        self.assertEqual(m.observe("frog", "b", "FROG", "Frog", T0 + 10 * MIN)[:2], (1, "no"))
        self.assertEqual(m.observe("frog", "c", "FROG", "Frog", T0 + 35 * MIN)[:2], (1, "no"))
        # 25 hours later: the earlier ones are more than 24 h ago
        self.assertEqual(m.observe("frog", "d", "FROG", "Frog", T0 + 25 * 3600)[:2], (0, "yes"))

    def test_unknown_while_the_memory_is_young(self):
        m = self.memory(since=T0 - 3600)
        self.assertEqual(m.observe("frog", "a", "FROG", "Frog", T0)[1], "unknown")
        self.assertEqual(m.observe("frog", "b", "FROG", "Frog", T0 + 60)[1], "no")

    def test_the_tenth_follower_within_30_minutes_makes_a_burst_once(self):
        m = self.memory()
        m.observe("frog", "first", "FROG", "Frog", T0)
        bursts = [m.observe("frog", f"f{i}", "FROG", "Frog", T0 + i * MIN)[2] for i in range(1, 13)]
        self.assertEqual([b is not None for b in bursts], [False] * 9 + [True, False, False])
        self.assertEqual(bursts[9]["mint"], "first")

    def test_followers_after_30_minutes_do_not_count(self):
        m = self.memory()
        m.observe("frog", "first", "FROG", "Frog", T0)
        for i in range(9):
            m.observe("frog", f"f{i}", "FROG", "Frog", T0 + i * MIN)
        self.assertIsNone(m.observe("frog", "late", "FROG", "Frog", T0 + 31 * MIN)[2])

    def test_a_token_that_is_not_first_starts_no_window(self):
        m = self.memory()
        m.observe("frog", "a", "FROG", "Frog", T0)
        for i in range(1, 12):
            _, _, burst, _ = m.observe("frog", f"b{i}", "FROG", "Frog", T0 + i * 60)
        self.assertEqual(set(m.firsts), {"frog"})
        self.assertEqual(m.firsts["frog"]["mint"], "a")

    def test_state_round_trip(self):
        m = self.memory()
        m.observe("frog", "a", "FROG", "Frog", T0)
        again = self.memory(since=T0)
        again.load(json.loads(json.dumps(m.to_state())), T0 + 60)
        self.assertEqual(again.since, T0 - 2 * DAY)
        self.assertEqual(again.observe("frog", "b", "FROG", "Frog", T0 + 60)[:2], (1, "no"))


class RecordingTests(Base):
    def test_every_launch_gets_a_row(self):
        v = self.viral()
        v.on_launch("m1", "Frog", "FROG", T0)
        v.on_launch("m2", "Frog again", "$frog", T0 + 60)
        v.on_launch("m3", "Trump Cat", "TCAT", T0 + 120)
        v.save(T0 + 130)
        got = rows(self.folder("launches-2027-01-15.csv"))
        self.assertEqual(list(got[0]), vr.LAUNCH_COLUMNS)
        self.assertEqual([(r["token_address"], r["symbol_key"], r["same_symbol_prev_30m"],
                           r["first_of_name_24h"], r["watchlist_entry"], r["watchlist_category"])
                          for r in got],
                         [("m1", "frog", "0", "yes", "", ""), ("m2", "frog", "1", "no", "", ""),
                          ("m3", "tcat", "0", "yes", "Donald Trump", "politician")])

    def test_a_watchlist_match_is_flagged_at_once(self):
        v = self.viral()
        v.on_launch("m3", "Trump Cat", "TCAT", T0)
        v.save(T0 + 1)
        f = self.flags()["m3"]
        self.assertEqual((f["by_watchlist"], f["watchlist_entry"], f["by_name_burst"]),
                         ("yes", "Donald Trump", "no"))
        self.assertEqual(f["flagged_utc"], "2027-01-15T08:00:00Z")
        self.assertEqual(f["watch_until_utc"], "2027-01-16T08:00:00Z")

    def test_a_name_burst_flags_the_first_token_at_the_tenth_follower(self):
        v = self.viral()
        v.on_launch("first", "Frog", "FROG", T0)
        for i in range(1, 10):
            v.on_launch(f"f{i}", "Frog", "FROG", T0 + i * MIN)
        v.save(T0 + 10 * MIN)
        self.assertNotIn("first", self.flags())                      # only 9 followers so far
        v.on_launch("f10", "Frog", "FROG", T0 + 12 * MIN)
        v.on_launch("f11", "Frog", "FROG", T0 + 13 * MIN)
        v.save(T0 + 14 * MIN)
        flags = self.flags()
        self.assertEqual(set(flags), {"first"})                      # never the copies
        f = flags["first"]
        self.assertEqual((f["by_name_burst"], f["name_burst_utc"], f["created_utc"]),
                         ("yes", "2027-01-15T08:12:00Z", "2027-01-15T08:00:00Z"))
        self.assertEqual(f["same_symbol_followers_30m"], "11")       # updated as they come

    def test_no_burst_while_first_of_name_is_unknown(self):
        v = self.viral(history=False)
        v.on_launch("first", "Frog", "FROG", T0)
        for i in range(1, 12):
            v.on_launch(f"f{i}", "Frog", "FROG", T0 + i * MIN)
        v.save(T0 + 13 * MIN)
        self.assertEqual(self.flags(), {})
        self.assertEqual(rows(self.folder("launches-2027-01-15.csv"))[0]["first_of_name_24h"],
                         "unknown")

    def test_an_error_never_escapes(self):
        v = self.viral()
        v.memory.observe = None                                      # broken on purpose
        with self.assertLogs("viral", level="ERROR"):
            v.on_launch("m1", "Frog", "FROG", T0)                    # logged, not raised

    def test_a_symbol_with_no_letters_is_recorded_without_a_burst(self):
        v = self.viral()
        v.on_launch("m1", "🚀", "🚀", T0)
        v.save(T0 + 1)
        r = rows(self.folder("launches-2027-01-15.csv"))[0]
        self.assertEqual((r["symbol_key"], r["first_of_name_24h"]), ("", "unknown"))


class CheckTests(Base):
    def flagged(self, mint="m1"):
        v = self.viral()
        v.on_launch(mint, "Trump Cat", "TCAT", T0)
        return v

    def trader(self, v):
        return v.traders["v1"]

    def test_only_flagged_tokens_are_checked(self):
        v = self.viral()
        v.on_launch("plain", "Frog", "FROG", T0)
        self.assertEqual(v.to_check(T0 + 60), [])
        v.on_launch("m1", "Trump Cat", "TCAT", T0 + 1)
        self.assertEqual(v.to_check(T0 + 60), ["m1"])

    def test_below_the_liquidity_nothing_is_bought(self):
        v = self.flagged()
        v.apply([pair("m1", liquidity=49_999)], T0 + 60)
        v.apply([pair("m1", liquidity=None)], T0 + 120)
        v.save(T0 + 121)
        f = self.flags()["m1"]
        self.assertEqual((f["checks"], f["max_liquidity_usd"], f["reached_liquidity_utc"],
                          f["bought_utc"]), ("2", "49999", "", ""))
        self.assertEqual(self.trader(v).open_positions, [])

    def test_at_the_liquidity_v1_buys_ten_dollars_with_slippage_once(self):
        v = self.flagged()
        v.apply([pair("m1", liquidity=50_000, price="0.002")], T0 + 60)
        pos = self.trader(v).open_positions[0]
        self.assertAlmostEqual(pos["entry_price"], 0.002 * 1.015)
        self.assertEqual(pos["cost_usd"], 10)
        v.apply([pair("m1", liquidity=80_000, price="0.002")], T0 + 120)
        v.save(T0 + 121)
        journal = rows(self.folder("v1", "journal.csv"))
        self.assertEqual([r["action"] for r in journal], ["BUY"])
        self.assertIn("viral flag and enough liquidity", journal[0]["reason"])
        entries = rows(self.folder("v1", "entries.csv"))
        self.assertEqual(entries[0]["buy_slippage_pct"], "1.5")
        f = self.flags()["m1"]
        self.assertEqual((f["reached_liquidity_utc"], f["bought_utc"], f["bought_by"]),
                         ("2027-01-15T08:01:00Z", "2027-01-15T08:01:00Z", "v1"))
        self.assertNotIn("m1", [r["token_address"] for r in v._watched(T0 + 180)])

    def test_the_watch_ends_after_watch_hours(self):
        v = self.flagged()
        self.assertEqual(v.to_check(T0 + 23 * 3600), ["m1"])
        self.assertEqual(v.to_check(T0 + 24 * 3600 + 1), [])
        v.apply([pair("m1", liquidity=500_000)], T0 + 24 * 3600 + 1)
        self.assertEqual(self.trader(v).open_positions, [])

    def test_the_watched_list_is_capped_newest_first(self):
        cfg = copy.deepcopy(CFG)
        cfg["viral"]["max_watched"] = 2
        v = self.viral(cfg)
        for i in range(4):
            v.on_launch(f"m{i}", "Trump Cat", "TCAT", T0 + i)
        self.assertEqual(v.to_check(T0 + 10), ["m3", "m2"])

    def test_stop_loss_at_minus_25(self):
        v = self.flagged()
        v.apply([pair("m1", price="1.0")], T0 + 60)                   # entry 1.015
        v.apply([pair("m1", price="0.77")], T0 + 120)                 # -24.1%
        self.assertEqual(len(self.trader(v).open_positions), 1)
        v.apply([pair("m1", price="0.75")], T0 + 180)                 # -26.1%
        self.assertEqual(self.trader(v).open_positions, [])
        sell = [r for r in rows(self.folder("v1", "journal.csv")) if r["action"] == "SELL"]
        self.assertIn("stop loss", sell[0]["reason"])

    def test_everything_sold_after_60_minutes_with_the_costs(self):
        v = self.flagged()
        v.apply([pair("m1", price="1.0")], T0 + 60)
        v.apply([pair("m1", price="3.0")], T0 + 60 + 59 * MIN)       # no take profit
        self.assertEqual(len(self.trader(v).open_positions), 1)
        v.apply([pair("m1", price="1.0")], T0 + 60 + 60 * MIN)
        self.assertEqual(self.trader(v).open_positions, [])
        sell = [r for r in rows(self.folder("v1", "journal.csv")) if r["action"] == "SELL"][0]
        self.assertIn("time exit", sell["reason"])
        self.assertAlmostEqual(float(sell["pnl_usd"]), 10 * (1 / 1.015 - 1) - 0.30, places=2)

    def test_an_open_position_is_checked_with_the_flags(self):
        v = self.flagged()
        v.apply([pair("m1")], T0 + 60)
        v.on_launch("m2", "Elon Dog", "EDOG", T0 + 70)
        self.assertEqual(v.to_check(T0 + 120), ["m1", "m2"])

    def test_a_failed_check_changes_nothing_but_the_counter(self):
        v = self.flagged()
        with self.assertLogs("viral", level="WARNING"):
            v.check_failed(T0 + 60, RuntimeError("502"))
        v.save(T0 + 61)
        with open(self.folder("health.json")) as fh:
            health = json.load(fh)
        self.assertEqual(health["last_hour"]["check_errors"], 1)
        self.assertEqual(self.flags()["m1"]["checks"], "0")

    def test_the_start_time_is_recorded_once(self):
        self.now[0] = T0 + 0.7
        v = self.viral()
        v.save(T0 + 1)
        with open(self.folder("v1", "positions.json")) as fh:
            self.assertEqual(json.load(fh)["started_utc"], "2027-01-15T08:00:00+00:00")
        self.now[0] = T0 + DAY
        self.viral().save(T0 + DAY)
        with open(self.folder("v1", "positions.json")) as fh:
            self.assertEqual(json.load(fh)["started_utc"], "2027-01-15T08:00:00+00:00")

    def test_a_restart_keeps_the_flags_and_the_name_memory(self):
        v = self.flagged()
        v.on_launch("f0", "Frog", "FROG", T0 + 5)
        v.save(T0 + 10)
        v.save_state(T0 + 10)
        self.now[0] = T0 + 3600
        again = vr.Viral(CFG, self.d, lambda: self.now[0])
        self.assertEqual(again.to_check(T0 + 3600), ["m1"])
        self.assertEqual(again.memory.observe("frog", "f1", "FROG", "Frog", T0 + 3600)[1], "no")
        self.assertEqual(again.memory.since, v.memory.since)


class StoppedTests(CheckTests):
    """config.toml as it is: v1 stopped on 2026-12-06 (9 closed trades, all losses). The
    flagging, the checks and the recording go on; nothing is bought."""

    def viral(self, cfg=None, history=True):
        return super().viral(cfg or REAL, history)

    def test_v1_is_stopped_in_the_real_config(self):
        (v1,) = [v for v in REAL["viral"]["versions"] if v["name"] == "v1"]
        self.assertIs(v1.get("stopped"), True)
        self.assertNotIn("stopped", [v for v in CFG["viral"]["versions"] if v["name"] == "v1"][0])

    def test_a_flagged_token_at_the_liquidity_is_recorded_but_not_bought(self):
        v = self.flagged()
        self.assertFalse(self.trader(v).buying)
        self.assertEqual(v.to_check(T0 + 60), ["m1"])          # still checked
        v.apply([pair("m1", liquidity=80_000, price="0.002")], T0 + 60)
        v.save(T0 + 61)
        self.assertEqual(self.trader(v).open_positions, [])
        self.assertEqual(rows(self.folder("v1", "journal.csv")), [])
        f = self.flags()["m1"]
        self.assertEqual((f["by_watchlist"], f["reached_liquidity_utc"], f["max_liquidity_usd"],
                          f["bought_utc"], f["bought_by"]),
                         ("yes", "2027-01-15T08:01:00Z", "80000", "", ""))

    # (CheckTests' buying tests are for a running v1; here they are replaced by the test above)
    test_at_the_liquidity_v1_buys_ten_dollars_with_slippage_once = None
    test_an_open_position_is_checked_with_the_flags = None
    test_everything_sold_after_60_minutes_with_the_costs = None
    test_stop_loss_at_minus_25 = None


class RunnerTests(Base):
    def runner(self, api):
        cfg = copy.deepcopy(CFG)
        return lrb.RecordRunner(cfg, self.d, clock=lambda: self.now[0], viral_api=api)

    def test_the_recorder_feeds_the_viral_rows_and_recording_is_unchanged(self):
        def run(with_viral):
            with tempfile.TemporaryDirectory() as d:
                cfg = copy.deepcopy(CFG)
                cfg["launch_record"]["sample_pct"] = 100.0
                rec = LaunchRecorder(cfg, d, clock=lambda: T0)
                seen = []
                if with_viral:
                    rec.on_launch = lambda *a: seen.append(a)
                rec.connected(T0 - 1, "test")
                rec.on_logs([create_line(key(1), key(2), T0 - 1, "Trump Cat", "TCAT")], False, T0, 1)
                rec.on_logs([create_line(key(3), key(2), T0, "Frog", "FROG")], False, T0 + 1, 1)
                rec.finish_all()
                rec.flush(T0 + 2)
                health = rec.health(T0 + 2)
                out = {n: open(os.path.join(d, "launch-record", n)).read()
                       for n in os.listdir(os.path.join(d, "launch-record")) if n.endswith(".csv")}
                return out, health["days"], seen
        plain, plain_days, _ = run(False)
        hooked, hooked_days, seen = run(True)
        self.assertEqual(plain, hooked)
        self.assertEqual(plain_days, hooked_days)
        self.assertEqual([(a[1], a[2]) for a in seen], [("Trump Cat", "TCAT"), ("Frog", "FROG")])

    def test_a_broken_hook_never_stops_the_recording(self):
        rec = LaunchRecorder(CFG, self.d, clock=lambda: T0)

        def boom(*a):
            raise RuntimeError("boom")
        rec.on_launch = boom
        rec.on_logs([create_line(key(1), key(2), T0)], False, T0, 1)
        self.assertEqual(len(rec.launches), 1)

    def test_a_viral_step_checks_buys_and_saves(self):
        class Api:
            asked = []

            def pairs_for_tokens(self, addresses):
                self.asked.append(list(addresses))
                return [pair(a) for a in addresses]
        api = Api()
        runner = self.runner(api)
        runner.viral.memory.since = T0 - 2 * DAY
        runner.recorder.on_logs([create_line(key(1), key(2), T0, "Elon Cat", "ECAT")], False, T0, 1)
        self.now[0] = T0 + 60
        asyncio.run(runner.viral_step())
        mint = pf.b58encode(key(1))
        self.assertEqual(api.asked, [[mint]])
        self.assertEqual(runner.viral.traders["v1"].open_positions[0]["address"], mint)
        self.assertEqual(len(rows(self.folder("v1", "journal.csv"))), 1)
        self.assertTrue(rows(self.folder("launches-2027-01-15.csv")))

    def test_a_failing_dexscreener_is_counted_and_nothing_else_happens(self):
        class Down:
            def pairs_for_tokens(self, addresses):
                raise RuntimeError("answered with error 502")
        runner = self.runner(Down())
        runner.recorder.on_logs([create_line(key(1), key(2), T0, "Elon Cat", "ECAT")], False, T0, 1)
        self.now[0] = T0 + 60
        with self.assertLogs("viral", level="WARNING"):
            asyncio.run(runner.viral_step())
        with open(self.folder("health.json")) as fh:
            self.assertEqual(json.load(fh)["last_hour"]["check_errors"], 1)
        self.assertEqual(rows(self.folder("v1", "journal.csv")), [])

    def test_no_flag_no_request(self):
        class Never:
            def pairs_for_tokens(self, addresses):
                raise AssertionError("asked")
        runner = self.runner(Never())
        runner.recorder.on_logs([create_line(key(1), key(2), T0, "Frog", "FROG")], False, T0, 1)
        asyncio.run(runner.viral_step())                              # no AssertionError

    def test_turned_off_there_is_no_viral_and_no_folder(self):
        cfg = copy.deepcopy(CFG)
        cfg["viral"]["enabled"] = False
        runner = lrb.RecordRunner(cfg, self.d)
        self.assertIsNone(runner.viral)
        self.assertFalse(os.path.exists(self.folder()))


class ReportTests(Base):
    def make_results(self):
        v = self.viral()
        v.on_launch("w1", "Trump Cat", "TCAT", T0)                    # watchlist, reaches, bought
        v.on_launch("w2", "Elon Dog", "EDOG", T0 + 1)                 # watchlist, never reaches
        v.on_launch("first", "Frog", "FROG", T0 + 2)                  # a burst, reaches, bought
        for i in range(1, 11):
            v.on_launch(f"f{i}", "Frog", "FROG", T0 + 2 + i * MIN)
        v.apply([pair("w1"), pair("w2", liquidity=10_000), pair("first")], T0 + 20 * MIN)
        v.save(T0 + 20 * MIN)

    def test_viral_lines(self):
        from screener.compare import viral_lines
        self.make_results()
        (line, _) = viral_lines(self.folder(), "2027-01-15")
        self.assertIn("2027-01-15: name_burst 1 (reached the liquidity 1, bought 1); "
                      "watchlist_match 2 (reached the liquidity 1, bought 1); bought in all 2", line)
        self.assertIn("since the start: name_burst 1", line)
        self.assertEqual(viral_lines(os.path.join(self.d, "nothing"), "2027-01-15")[0],
                         "**Viral flags:** none recorded yet.")

    def test_the_daily_comparison_has_a_v1_column_and_the_lines(self):
        import io
        from unittest import mock
        import compare
        self.make_results()
        cfg = dict(REAL, files={"data_folder": self.d})     # the real config: v1 is stopped
        with mock.patch.object(compare, "load_config", lambda: cfg), \
                mock.patch.dict(os.environ, {"GITHUB_TOKEN": "", "GITHUB_REPOSITORY": ""}), \
                mock.patch("sys.argv", ["compare.py", "--date", "2027-01-15"]), \
                mock.patch("sys.stdout", io.StringIO()) as out:
            self.assertEqual(compare.main(), 0)
        text = out.getvalue()
        header = next(x for x in text.splitlines() if x.startswith("| | main"))
        self.assertTrue(header.rstrip().endswith("| viral v1 (stopped) |"), header)
        checklist = text.split("### Real-money checklist")[1].split("###")[0]
        self.assertNotIn("viral v1", checklist)        # a stopped strategy leaves the checklist
        self.assertIn("**Viral paper buying stopped:** viral v1 (no new buys; the flagging and "
                      "recording keep running", text)
        self.assertIn("**Viral flags**", text)
        self.assertIn("| viral: server | ✅", text)
        self.assertIn("(stopped: no new buys)", text)

    def test_the_health_row(self):
        from screener.health import INFO, OK, WARN, add_viral
        rows_ = []

        def add(name, status, detail, problem=None):
            rows_.append((name, status, detail))
        add_viral(add, self.d, CFG, datetime.fromtimestamp(T0, timezone.utc))
        self.assertEqual(rows_[-1][1], INFO)
        self.make_results()
        now = datetime.fromtimestamp(T0 + 25 * MIN, timezone.utc)
        add_viral(add, self.d, CFG, now)
        name, status, detail = rows_[-1]
        self.assertEqual((name, status), ("viral: server", OK))
        self.assertIn("2 by watchlist_match", detail)
        self.assertIn("1 flagged by name_burst", detail)
        self.assertIn("v1: 2 open", detail)
        add_viral(add, self.d, CFG, datetime.fromtimestamp(T0 + 5 * 3600, timezone.utc))
        self.assertEqual(rows_[-1][1], WARN)                          # nothing pushed for 5 h


class SetupTests(unittest.TestCase):
    def test_the_fixed_numbers(self):
        c = CFG["viral"]
        self.assertEqual((c["burst_window_minutes"], c["first_of_name_hours"], c["min_followers"],
                          c["min_liquidity_usd"], c["buy_amount_usd"], c["buy_slippage_pct"],
                          c["round_trip_cost_pct"]), (30, 24, 10, 50_000, 10, 1.5, 3))
        (v1,) = c["versions"]
        self.assertEqual((v1["name"], v1["stop_loss_pct"], v1["max_hold_minutes"],
                          v1.get("take_profit_pct"), v1.get("trailing_stop_pct")),
                         ("v1", 25, 60, None, None))
        liquid = {v["name"]: v for v in CFG["liquid"]["versions"]}
        self.assertEqual((liquid["l6"]["stop_loss_pct"], liquid["l6"]["max_hold_minutes"]),
                         (v1["stop_loss_pct"], v1["max_hold_minutes"]))
        self.assertEqual((CFG["liquid"]["buy_slippage_pct"], CFG["liquid"]["round_trip_cost_pct"]),
                         (c["buy_slippage_pct"], c["round_trip_cost_pct"]))

    def test_files_are_pushed_and_the_state_stays(self):
        for path in ("data/viral/launches-2027-01-15.csv", "data/viral/flags-2027-01-15.csv",
                     "data/viral/health.json", "data/viral/v1/journal.csv",
                     "data/viral/v1/positions.json", "data/viral/v1/entries.csv"):
            self.assertNotEqual(subprocess.run(["git", "check-ignore", "-q", path],
                                               cwd=HERE).returncode, 0, path)
        for path in ("data/viral/state.json", "data/viral/v1/positions.json.tmp"):
            self.assertEqual(subprocess.run(["git", "check-ignore", "-q", path],
                                            cwd=HERE).returncode, 0, path)
        with open(os.path.join(HERE, "deploy", "push_results.sh")) as fh:
            self.assertIn("data/viral)", fh.read())

    def test_the_service_restarts_when_the_section_changes(self):
        self.assertIn("viral", launch_bot.CONFIG_SECTIONS)

    def test_no_wallet_words(self):
        with open(os.path.join(HERE, "screener", "viral.py")) as fh:
            source = fh.read().lower()
        for word in ("private_key", "keypair", "sign_transaction", "sendtransaction"):
            self.assertNotIn(word, source)


if __name__ == "__main__":
    unittest.main()


# ---------------------------------------------------------------------
# post_match (recording only): launches matching an X post's words within 10 minutes of it
# ---------------------------------------------------------------------

def stamp(t):
    return vr.iso(t)


class PostMatchBase(Base):
    def post(self, pid, posted, text, seen=None, account="elonmusk"):
        """Save a post the way the X post watcher does (data/xposts/posts-YYYY-MM-DD.csv)."""
        folder = os.path.join(self.d, "xposts")
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, f"posts-{vr.utc(posted):%Y-%m-%d}.csv")
        new = not os.path.exists(path)
        with open(path, "a", newline="") as fh:
            w = csv.writer(fh)
            if new:
                w.writerow(["account", "post_id", "posted_utc", "seen_utc", "text"])
            w.writerow([account, pid, stamp(posted), stamp(seen or posted + 120), text])

    def pm_flags(self):
        return {k: r for k, r in self.flags().items() if r["by_post_match"] == "yes"}


class PostMatchFlagTests(PostMatchBase):
    def test_a_launch_between_the_post_and_the_moment_it_was_seen_is_flagged(self):
        v = self.viral()
        v.on_launch("m1", "Grok Pup", "GPUP", T0 + 60)              # before the post was read
        self.post("p1", T0, "Grok is coming", seen=T0 + 120)
        self.assertEqual(v.read_posts(T0 + 130), 1)
        v.save(T0 + 131)
        f = self.pm_flags()["m1"]
        self.assertEqual((f["post_id"], f["post_account"], f["matched_word"], f["post_posted_utc"],
                          f["created_utc"]),
                         ("p1", "elonmusk", "grok", stamp(T0), stamp(T0 + 60)))
        self.assertEqual((f["by_watchlist"], f["by_name_burst"]), ("yes", "no"))  # Grok: a brand
        self.assertEqual(f["watch_until_utc"], stamp(T0 + 130 + 24 * 3600))

    def test_later_launches_in_the_window_match_and_others_do_not(self):
        v = self.viral()
        self.post("p1", T0, "Pepe frogs everywhere")
        v.read_posts(T0 + 120)
        v.on_launch("before", "Pepe Old", "POLD", T0 - 30)           # before the post
        v.on_launch("inside", "Frogs United", "FRGU", T0 + 9 * MIN)   # in the 10 minutes
        v.on_launch("after", "Pepe Late", "PLATE", T0 + 11 * MIN)     # after them
        v.read_posts(T0 + 11 * MIN)                                   # the window closes
        v.on_launch("later", "Pepe Again", "PAGN", T0 + 12 * MIN)
        v.save(T0 + 13 * MIN)
        self.assertEqual(set(self.pm_flags()), {"inside"})
        self.assertEqual(self.pm_flags()["inside"]["matched_word"], "frogs")
        self.assertEqual(v.open_posts, [])

    def test_each_post_is_read_once(self):
        v = self.viral()
        self.post("p1", T0, "pepe")
        self.assertEqual(v.read_posts(T0 + 60), 1)
        self.assertEqual(v.read_posts(T0 + 120), 0)

    def test_common_words_are_ignored_and_the_list_can_be_edited(self):
        v = self.viral()
        v.on_launch("m1", "The Greatest Team", "TEAM", T0 + 30)
        v.on_launch("m2", "Big Read", "BIGR", T0 + 31)
        self.post("p1", T0, "the greatest team ever, a big read")
        v.read_posts(T0 + 60)
        v.save(T0 + 61)
        self.assertEqual(self.pm_flags(), {})
        cfg = copy.deepcopy(CFG)
        cfg["viral"]["post_match_ignore_words"] = [w for w in CFG["viral"]["post_match_ignore_words"]
                                                   if w != "team"]
        with tempfile.TemporaryDirectory() as d:
            self.d = d
            v = self.viral(cfg)
            v.on_launch("m1", "The Greatest Team", "TEAM", T0 + 30)
            self.post("p1", T0, "the greatest team ever")
            v.read_posts(T0 + 60)
            v.save(T0 + 61)
            self.assertEqual(self.pm_flags()["m1"]["matched_word"], "team")

    def test_at_most_20_flags_a_post_and_the_rest_are_counted(self):
        v = self.viral()
        self.post("p1", T0, "dogecoin forever")
        v.read_posts(T0 + 10)
        for i in range(25):
            v.on_launch(f"d{i}", "Dogecoin Kid", f"DK{i}", T0 + 20 + i)
        v.save(T0 + 60)
        self.assertEqual(len(self.pm_flags()), 20)
        with open(self.folder("health.json")) as fh:
            health = json.load(fh)
        self.assertEqual(health["last_hour"]["post_match_dropped"], 5)
        self.assertEqual(health["post_match_dropped_by_day"], {"2027-01-15": 5})
        self.assertEqual(health["last_hour"]["flags_post_match"], 20)

    def test_a_post_too_old_for_the_launch_memory_is_skipped(self):
        v = self.viral()
        self.post("p1", T0 - 3600, "pepe")
        self.assertEqual(v.read_posts(T0), 0)

    def test_turned_off_nothing_is_read(self):
        cfg = copy.deepcopy(CFG)
        cfg["viral"]["post_match"] = False
        v = self.viral(cfg)
        self.post("p1", T0, "pepe")
        v.on_launch("m1", "Pepe", "PEPE", T0 + 10)
        self.assertEqual(v.read_posts(T0 + 60), 0)
        v.save(T0 + 61)
        self.assertEqual(self.pm_flags(), {})


class PostMatchCheckTests(PostMatchBase):
    def flagged(self, name="Pepe Frog", symbol="PFROG", launched=T0 + 30):
        v = self.viral()
        self.post("p1", T0, "pepe time")
        v.read_posts(T0 + 5)
        v.on_launch("m1", name, symbol, launched)
        return v

    def test_never_bought_even_with_enough_liquidity(self):
        v = self.flagged()
        v.apply([pair("m1", liquidity=500_000)], T0 + 120)
        v.save(T0 + 121)
        self.assertEqual(v.traders["v1"].open_positions, [])
        f = self.pm_flags()["m1"]
        self.assertEqual((f["max_liquidity_usd"], f["reached_liquidity_utc"] != "", f["bought_utc"]),
                         ("500000", True, ""))

    def test_a_watchlist_token_is_still_bought_and_still_measured(self):
        v = self.flagged(name="Elon Pepe", symbol="EPEPE")             # watchlist and post_match
        v.apply([pair("m1", liquidity=60_000, price="1.0")], T0 + 95)
        self.assertEqual(len(v.traders["v1"].open_positions), 1)
        v.apply([pair("m1", liquidity=70_000, price="1.2")], T0 + 30 + 5 * MIN + 10)
        v.save(T0 + 400)
        f = self.pm_flags()["m1"]
        self.assertEqual((f["liquidity_1m_usd"], f["liquidity_5m_usd"]), ("60000", "70000"))

    def test_checkpoints_from_the_launch_with_their_real_times(self):
        v = self.flagged(launched=T0 + 30)
        launch = T0 + 30
        v.apply([pair("m1", liquidity=None, price="0.001")], launch + 50)   # before 1 minute
        v.apply([pair("m1", liquidity=None, price="0.001")], launch + 70)   # 1 minute
        v.apply([pair("m1", liquidity=12_000, price="0.002")], launch + 5 * MIN + 30)
        v.apply([pair("m1", liquidity=None, price="0.002")], launch + 25 * MIN)  # 15 min: too late
        v.apply([], launch + 60 * MIN + 10)                               # 60: no answer...
        v.apply([pair("m1", liquidity=30_000, price="0.004")], launch + 61 * MIN)  # ...then one
        v.save(launch + 62 * MIN)
        f = self.pm_flags()["m1"]
        self.assertEqual((f["price_1m_usd"], f["liquidity_1m_usd"], f["at_1m_utc"]),
                         ("0.001", "", stamp(launch + 70)))
        self.assertEqual((f["price_5m_usd"], f["liquidity_5m_usd"], f["at_5m_utc"]),
                         ("0.002", "12000", stamp(launch + 5 * MIN + 30)))
        self.assertEqual((f["price_15m_usd"], f["at_15m_utc"]), ("", "missed"))
        self.assertEqual((f["price_60m_usd"], f["liquidity_60m_usd"], f["at_60m_utc"]),
                         ("0.004", "30000", stamp(launch + 61 * MIN)))
        self.assertEqual((f["max_liquidity_usd"], f["reached_liquidity_utc"]), ("30000", ""))

    def test_followed_for_24_hours(self):
        v = self.flagged()
        self.assertIn("m1", v.to_check(T0 + 23 * 3600))
        self.assertNotIn("m1", v.to_check(T0 + 30 + 24 * 3600 + 60))

    def test_only_the_four_checkpoints_are_allowed(self):
        cfg = copy.deepcopy(CFG)
        cfg["viral"]["post_match_checkpoints_minutes"] = [1, 2]
        with self.assertRaises(ValueError):
            vr.Viral(cfg, self.d, lambda: T0)


class PostMatchRestartTests(PostMatchBase):
    def test_an_open_post_and_recent_launches_survive_a_restart(self):
        v = self.viral()
        v.on_launch("early", "Pepe Early", "PEARLY", T0 + 10)        # before any post is read
        self.post("p1", T0, "pepe")
        v.read_posts(T0 + 20)
        v.on_launch("m0", "Frog", "FROG", T0 + 25)
        v.save(T0 + 30)
        v.save_state(T0 + 30)
        self.post("p2", T0 + 40, "frog")                             # saved while restarting
        self.now[0] = T0 + 60
        again = vr.Viral(CFG, self.d, lambda: self.now[0])
        again.memory.since = T0 - 2 * DAY
        self.assertEqual([p["id"] for p in again.open_posts], ["p1"])
        again.read_posts(T0 + 70)                                     # p2 matches nothing earlier
        again.on_launch("late", "Pepe Later", "PLATER", T0 + 120)    # p1's window is still open
        again.on_launch("frog2", "Frog Two", "FROG2", T0 + 130)      # p2's window
        again.save(T0 + 140)
        flags = self.pm_flags()
        self.assertEqual(flags["early"]["post_id"], "p1")
        self.assertEqual(flags["late"]["post_id"], "p1")
        self.assertEqual(flags["frog2"]["post_id"], "p2")
        self.assertNotIn("m0", flags)                                 # FROG was before p2

    def test_old_flag_files_without_the_new_columns_still_load(self):
        os.makedirs(self.folder(), exist_ok=True)
        old = [c for c in vr.FLAG_COLUMNS if c not in ("by_post_match", "post_id", "matched_word")
               and not c[:3] in ("pri", "liq", "at_")][:17]
        with open(self.folder("flags-2027-01-15.csv"), "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=old)
            w.writeheader()
            w.writerow({k: "" for k in old} | {"flagged_utc": stamp(T0), "token_address": "old",
                                               "by_watchlist": "yes", "by_name_burst": "no",
                                               "checks": "0",
                                               "watch_until_utc": stamp(T0 + DAY)})
        v = self.viral()
        self.assertEqual(v.to_check(T0 + 60), ["old"])
        v.apply([pair("old", liquidity=10)], T0 + 60)
        v.save(T0 + 61)
        self.assertEqual(self.flags()["old"]["by_post_match"], "")


class PostMatchReportTests(PostMatchBase):
    def make(self):
        v = self.viral()
        self.post("p1", T0, "pepe and dogecoin")
        v.read_posts(T0 + 5)
        v.on_launch("m1", "Pepe Frog", "PFROG", T0 + 30)
        v.apply([pair("m1", liquidity=8_000, price="0.001")], T0 + 95)
        v.apply([pair("m1", liquidity=60_000, price="0.0015")], T0 + 30 + 5 * MIN + 5)
        for i in range(22):
            v.on_launch(f"d{i}", "Dogecoin", f"DOGE{i}", T0 + 40 + i)
        v.save(T0 + 600)

    def test_the_daily_comparison_line(self):
        from screener.compare import viral_lines
        self.make()
        text = "\n".join(viral_lines(self.folder(), "2027-01-15"))
        self.assertIn("**post_match flags** (recording only, never bought", text)
        # 1 PFROG + 22 Dogecoin launches matched one post: 20 flagged, 3 dropped by the cap
        self.assertIn("2027-01-15: 20 flagged (1 post(s)), 1 reached the liquidity, highest "
                      "liquidity $60,000; 3 dropped by the cap", text)

    def test_the_hourly_x_report(self):
        from screener import xposts_report as rep
        self.make()
        text = "\n".join(rep.build(self.d, CFG["xposts"], vr.utc(T0 + 3600)))
        self.assertIn("post_match flags (DexScreener, recording only):", text)
        self.assertIn("| PFROG | pepe | +0%, liq $8,000 @1.1m | +50%, liq $60,000 @5.1m | – | – | "
                      "$60,000 | yes |", text)

    def test_the_health_row(self):
        from datetime import datetime, timezone
        from screener.health import add_viral
        self.make()
        got = []
        add_viral(lambda *a: got.append(a), self.d, CFG,
                  datetime.fromtimestamp(T0 + 900, timezone.utc))
        self.assertIn("20 by post_match (3 dropped by the cap)", got[0][2])

    def test_the_settings(self):
        c = CFG["viral"]
        self.assertEqual((c["post_match"], c["post_match_window_minutes"],
                          c["post_match_max_per_post"], c["post_match_watch_hours"],
                          c["post_match_checkpoints_minutes"]), (True, 10, 20, 24, [1, 5, 15, 60]))
        for w in ("team", "the", "greatest", "read", "new", "one", "big"):
            self.assertIn(w, c["post_match_ignore_words"])
        self.assertEqual([v["name"] for v in c["versions"]], ["v1"])  # v1 unchanged, alone
