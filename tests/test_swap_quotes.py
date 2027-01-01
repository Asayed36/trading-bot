"""Checks for the Jupiter swap quotes of l3's paper trades (screener/swap_quotes.py): recording
only, never in the way of a paper trade. Every quote here is fake. Run with:
python -m unittest -v
"""

import copy
import csv
import io
import os
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from datetime import timedelta
from unittest import mock

import requests

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import main_1min as m1  # noqa: E402
from run import load_config  # noqa: E402
from screener import swap_quotes as sq  # noqa: E402
from tests.test_liquid import CFG, HERE, NOW, FilteredApi  # noqa: E402

REAL = load_config()
C = REAL["swap_quotes"]
SOL_USD = 50.0
TOKEN = "TokenAAA"


class Resp:
    def __init__(self, data, status=200):
        self.data, self.status_code = data, status

    def json(self):
        if self.data is None:
            raise ValueError("not JSON")
        return self.data


def answer(out, **kw):
    return Resp({"outAmount": str(out), "router": "metis", "feeBps": 10, "feeMint": sq.SOL,
                 "priceImpact": -0.25, "signatureFeeLamports": 0, "prioritizationFeeLamports": 0,
                 "rentFeeLamports": 0, "transaction": None, **kw})


NO_ROUTE = Resp({"error": "No routes found"}, 400)


def position(token=TOKEN, market=2.0, sells=()):
    return {"address": token, "symbol": token[-3:], "cost_usd": 10.0, "entry_price": market * 1.015,
            "market_price_at_entry": market,
            "sells": [{"fraction": f, "price": p, "reason": r} for f, p, r in sells]}


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.d, self.calls, self.answers = self.tmp.name, [], []
        self.t, self.sol = 1000.0, SOL_USD
        self.q = sq.QuoteRecorder(self.d, C, lambda: self.sol, get=self.get,
                                  clock=lambda: 1_800_000_000 + self.t, mono=lambda: self.t,
                                  sleep=self.sleep)

    def sleep(self, seconds):
        self.t += seconds

    def get(self, url, **kw):
        self.calls.append((url, kw))
        a = self.answers.pop(0)
        if isinstance(a, Exception):
            raise a
        return a

    def go(self, trades, *answers):
        self.answers = list(answers)
        for trade in trades:                       # one at a time: a fake clock is shared
            for t in self.q.submit([trade]):
                t.join(10)
        self.assertEqual(self.answers, [])
        return sq.read_rows(self.d)

    def sell(self, *sells, token=TOKEN, market=2.0):
        pos = position(token, market, sells)
        return sq.sell_trades([{"position": pos}] * len(sells))


class RecordTests(Base):
    def test_a_buy_is_quoted_now_and_5_seconds_later_without_wallet_or_key(self):
        now, late = self.go([sq.buy_trade(position())], answer(5_000_000), answer(4_900_000))
        for url, kw in self.calls:
            self.assertEqual(url, "https://api.jup.ag/swap/v2/order")
            self.assertEqual(kw["params"], {"inputMint": sq.SOL, "outputMint": TOKEN,
                                            "amount": "200000000"})        # $10 at $50 a SOL
            self.assertEqual(kw["timeout"], 4)
            self.assertEqual(list(kw["headers"]), ["User-Agent"])
        self.assertEqual((now["side"], now["status"], now["in_amount"], now["out_amount"]),
                         ("buy", "ok", "200000000", "5000000"))
        self.assertEqual((now["paper_price_usd"], now["paper_fill_price_usd"]), ("2", "2.03"))
        self.assertEqual((now["sol_amount"], now["usd_amount"]), ("0.200000000", "10.0000"))
        self.assertEqual((now["price_impact_pct"], now["jupiter_fee_bps"], now["router"]),
                         ("-0.2500", "10", "metis"))
        self.assertEqual((now["est_base_fee_sol"], now["est_priority_fee_sol"]),
                         ("0.000005000", "0.000500000"))
        self.assertEqual([(r["delay_seconds"], r["actual_delay_seconds"]) for r in (now, late)],
                         [("0", "0.00"), ("5", "5.00")])

    def test_sells_use_the_matching_share_of_the_quoted_amount_even_after_a_restart(self):
        self.go([sq.buy_trade(position())], answer(5_000_001), answer(4_900_000))
        self.q = sq.QuoteRecorder(self.d, C, lambda: SOL_USD, get=self.get, mono=lambda: self.t,
                                  sleep=self.sleep)                       # a restart in between
        self.calls.clear()
        rows = self.go(self.sell((0.5, 3.0, "take profit"), (0.5, 2.8, "trailing stop")),
                       answer(140_000_000), answer(1), answer(130_000_000), answer(1))
        self.assertEqual([c[1]["params"]["amount"] for c in self.calls],
                         ["2500000", "2450000", "2500000", "2450000"])    # each chain its own
        self.assertEqual({(c[1]["params"]["inputMint"], c[1]["params"]["outputMint"])
                          for c in self.calls}, {(TOKEN, sq.SOL)})
        self.assertEqual([(r["sell_reason"], r["fraction"], r["paper_price_usd"]) for r in rows[2::2]],
                         [("take profit", "0.5", "3"), ("trailing stop", "0.5", "2.8")])
        self.assertEqual((rows[2]["sol_amount"], rows[2]["usd_amount"]), ("0.140000000", "7.0000"))

    def test_no_route_is_told_from_errors(self):
        self.go([sq.buy_trade(position())], answer(5_000_000), answer(5_000_000))
        cases = [(NO_ROUTE, "no route", "No routes found"),
                 (Resp({"error": "Failed to get quotes"}, 400), "no route", "Failed to get quotes"),
                 (Resp({"error": "Too many"}, 429), "error", "rate limited (429)"),
                 (requests.Timeout("slow"), "error", "timeout"),
                 (requests.ConnectionError("x"), "error", "no answer: ConnectionError"),
                 (Resp(None, 502), "error", "HTTP 502"),
                 (Resp({"error": "not a valid token mint"}, 400), "error",
                  "HTTP 400 not a valid token mint"),
                 (Resp({"foo": 1}), "error", "no amount in the answer")]
        for i in range(0, len(cases), 2):
            rows = self.go(self.sell((1.0, 2.0, "time exit")), cases[i][0], cases[i + 1][0])
            self.assertEqual([(r["status"], r["error"]) for r in rows[-2:]],
                             [c[1:] for c in cases[i:i + 2]])

    def test_without_a_buy_quote_or_a_sol_price_nothing_is_asked(self):
        rows = self.go(self.sell((1.0, 2.0, "time exit")))
        self.sol = None
        rows = self.go([sq.buy_trade(position())])
        self.assertEqual(self.calls, [])
        self.assertEqual([(r["status"], r["error"]) for r in rows],
                         [("error", "no buy quote, so the token amount is unknown")] * 2
                         + [("error", "SOL price unknown")] * 2)

    def test_our_own_limit_stays_under_jupiters(self):
        self.q.c = dict(C, max_requests_per_minute=3)
        rows = self.go([sq.buy_trade(position(f"T{i}")) for i in range(2)], *[answer(5)] * 3)
        self.assertEqual(rows[-1]["error"], "not asked: own limit per minute")
        self.t += 60
        self.go([sq.buy_trade(position("T9"))], answer(5), answer(5))
        self.assertLess(C["max_requests_per_minute"], 30)


class NeverInTheWayTests(unittest.TestCase):
    """The bot's own files must be the same whatever the quotes do."""

    def run_bot(self, get=None, recorder=None):
        d = self.enterContext(tempfile.TemporaryDirectory())
        bot = m1.MainOneMinute(copy.deepcopy(CFG), d, FilteredApi())
        folder = os.path.join(d, "main-1min", "liquid", "l3")
        if get:
            recorder = sq.QuoteRecorder(folder, C, lambda: SOL_USD, get=get)
        if recorder:
            bot.quotes_for, bot.quotes = "l3", recorder
        started = time.time()
        with mock.patch.object(m1, "now_utc", lambda: NOW), \
                mock.patch("screener.paper_trader.now_utc", lambda: NOW):    # its start stamps
            for minutes in (0, 1, 30, 31):               # the buys, then l3's time exits
                bot.run_once(NOW + timedelta(minutes=minutes), lambda *a: None)
        took, files = time.time() - started, {}
        for root, _, names in os.walk(d):
            for n in names:
                if n != sq.FILE:
                    with open(os.path.join(root, n)) as fh:
                        files[os.path.relpath(os.path.join(root, n), d)] = fh.read()
        return files, took, folder

    def test_hanging_or_broken_quotes_change_no_file_and_delay_nothing(self):
        plain, _, _ = self.run_bot()
        self.assertIn("SELL", plain["main-1min/liquid/l3/journal.csv"])
        release = threading.Event()
        self.addCleanup(release.set)

        def hang(url, **kw):
            release.wait(30)
            raise requests.Timeout()

        class Broken:
            def submit(self, trades):
                raise RuntimeError("anything")
        hung, took, _ = self.run_bot(get=hang)
        self.assertEqual(hung, plain)
        self.assertLess(took, 10)                         # it waited for no quote
        with self.assertLogs("main_1min", "ERROR"):
            broken, _, _ = self.run_bot(recorder=Broken())
        self.assertEqual(broken, plain)

    def test_every_l3_trade_and_only_l3s_is_handed_over_after_the_saves(self):
        seen = []

        class Spy:
            def submit(spy, trades):
                l3 = os.path.join(self.folder, "l3", "journal.csv")
                with open(l3) as fh:                       # already saved at this moment
                    seen.append((trades, fh.read()))
        real = m1.MainOneMinute.__init__

        def init(bot, cfg, d, *a, **k):
            self.folder = os.path.join(d, "main-1min", "liquid")
            real(bot, cfg, d, *a, **k)
        with mock.patch.object(m1.MainOneMinute, "__init__", init):
            files, _, _ = self.run_bot(recorder=Spy())
        rows = list(csv.DictReader(io.StringIO(files["main-1min/liquid/l3/journal.csv"])))
        handed = [(t["side"].upper(), t["token"]) for trades, _ in seen for t in trades]
        self.assertEqual(sorted(handed), sorted((r["action"], r["token_address"]) for r in rows))
        for trades, journal in seen:
            for t in trades:
                self.assertIn(t["token"], journal)

    def test_a_test_run_and_the_bot_alone_ask_nothing(self):
        bot = m1.MainOneMinute(CFG, self.enterContext(tempfile.TemporaryDirectory()), FilteredApi())
        self.assertIsNone(bot.quotes)
        self.assertEqual(m1.make_quotes(dict(REAL, swap_quotes=dict(C, enabled=False)), "/x"),
                         (None, None))

    def test_make_quotes_reads_sol_from_the_minute_log_then_the_backdrop(self):
        d = self.enterContext(tempfile.TemporaryDirectory())
        name, q = m1.make_quotes(REAL, d)
        self.assertEqual((name, q.folder), ("l3", os.path.join(d, "main-1min/liquid/l3")))
        with mock.patch.object(m1.PaperTrader, "backdrop", lambda: {"sol_price_usd": 61.5}):
            self.assertEqual(q.sol_price(), 61.5)
            with mock.patch.object(m1.MarketLog, "price", lambda s, when, column: 60.0):
                self.assertEqual(m1.make_quotes(REAL, d)[1].sol_price(), 60.0)


class ComparisonTests(Base):
    def line(self, pnl=None):
        return sq.comparison_line(self.d, "l3", 4.5, pnl or {})[0]

    def trade(self, token, buy, sells, *answers):
        self.go([sq.buy_trade(position(token))], *buy)
        self.go(self.sell(*sells, token=token), *answers)

    def test_the_cost_and_the_result_on_complete_trades(self):
        # paper: 2.0 -> 2.2 (+10%); quoted: $10 in, $10.45 out: the cost is 5% of the $11
        self.trade("Tok1", [answer(1000), answer(1000)], [(1.0, 2.2, "time exit")],
                   answer(209_000_000), answer(198_000_000))
        text = self.line({"Tok1": 0.55, "Other": 99})
        self.assertIn("1 trade(s) with complete quotes; average round-trip cost 5.0% quoted", text)
        # + 2 transactions of 0.000505 SOL at $50: $0.0505 of $11
        self.assertIn("5.5% with estimated network and priority fees, against 4.5% assumed", text)
        self.assertIn("quoted 5 s later +5.0 points (1 trade(s))", text)
        self.assertIn("$+0.45 quoted, $+0.40 with the fees, $+0.55 on paper", text)
        self.assertIn("could not be sold (no route): 0; 0 quote(s) failed. Under 30", text)

    def test_a_partial_sell_counts_only_when_the_whole_position_is_quoted(self):
        self.trade("Tok2", [answer(1000), answer(1000)], [(0.5, 3.0, "take profit")],
                   answer(150_000_000), answer(150_000_000))
        self.assertIn("0 trade(s) with complete quotes", self.line())
        self.go(self.sell((0.5, 2.0, "time exit"), token="Tok2"),
                answer(100_000_000), answer(100_000_000))
        self.assertIn("1 trade(s) with complete quotes; average round-trip cost 0.0% quoted",
                      self.line())
        self.assertIn("$+2.50 quoted", self.line())

    def test_a_token_is_unsellable_only_when_both_quotes_find_no_route(self):
        two = [answer(1000), answer(1000)]
        self.trade("TokBAD", two, [(1.0, 2.0, "stop loss")], NO_ROUTE, NO_ROUTE)
        self.trade("TokNOW", two, [(1.0, 2.0, "stop loss")], NO_ROUTE, answer(190_000_000))
        self.trade("TokERR", two, [(1.0, 2.0, "stop loss")], requests.Timeout(), requests.Timeout())
        text = self.line()
        self.assertIn("could not be sold (no route): 1 (BAD), not in the result above: up to $10 "
                      "more would be lost", text)
        self.assertIn("0 trade(s) with complete quotes", text)
        self.assertIn("2 quote(s) failed", text)

    def test_a_sale_for_almost_nothing_is_listed_apart(self):
        self.trade("TokDRY", [answer(1000), answer(1000)], [(1.0, 2.0, "time exit")],
                   answer(19_000_000), answer(0))
        self.assertIn("nearly unsellable (under 10% of the paper value): 1 (DRY)", self.line())

    def test_a_slower_sell_of_the_other_chains_amount_is_not_complete(self):
        self.trade("Tok3", [answer(1000), requests.Timeout()], [(1.0, 2.0, "time exit")],
                   answer(190_000_000), answer(190_000_000))
        s = sq.summary(self.d)
        self.assertEqual((list(s["complete"]), s["slower"]), (["Tok3"], {}))

    def test_nothing_yet_and_in_the_daily_comparison(self):
        self.assertIn("no quotes recorded yet", self.line())
        import compare
        cfg = dict(REAL, files={"data_folder": self.d})
        with mock.patch.object(compare, "load_config", lambda: cfg), \
                mock.patch.dict(os.environ, {"GITHUB_TOKEN": "", "GITHUB_REPOSITORY": ""}), \
                mock.patch("sys.argv", ["compare.py", "--date", "2026-12-31"]), \
                mock.patch("sys.stdout", io.StringIO()) as out:
            self.assertEqual(compare.main(), 0)
        self.assertEqual(out.getvalue().count("**l3 real trading cost**"), 1)


class SetupTests(unittest.TestCase):
    def test_l3_is_unchanged_and_no_idea_was_added(self):
        l3 = next(v for v in REAL["liquid"]["versions"] if v["name"] == "l3")
        self.assertEqual(l3, {"name": "l3", "label": "main (1 min) liquid l3",
                              "folder": "main-1min/liquid/l3", "take_profit_pct": 50,
                              "take_profit_sell_fraction": 0.5, "trailing_stop_pct": 15,
                              "stop_loss_pct": 25, "max_hold_minutes": 30})
        with open(os.path.join(HERE, "lab", "results", "history.csv")) as fh:
            self.assertNotIn("quote", fh.read())

    def test_the_file_is_pushed_and_the_bot_restarts_on_its_settings(self):
        self.assertNotEqual(subprocess.run(
            ["git", "check-ignore", "-q", "data/main-1min/liquid/l3/quotes.csv"],
            cwd=HERE).returncode, 0)
        self.assertIn("swap_quotes", m1.CONFIG_SECTIONS)

    def test_no_wallet_no_key_no_order(self):
        with open(os.path.join(HERE, "screener", "swap_quotes.py")) as fh:
            code = fh.read().split('"""', 2)[2]
        for word in ("/execute", "/build", "taker", "x-api-key", "private", "requests.post",
                     "sign(", "environ"):
            self.assertNotIn(word, code)


if __name__ == "__main__":
    unittest.main()
