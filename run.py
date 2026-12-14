"""Solana memecoin screener with PAPER trading (pretend money only).

How to run it:
    python run.py            <- real data from DexScreener + RugCheck
    python run.py --demo     <- made-up example data, to see how it works offline
    python run.py --github-issues   <- also open/close GitHub issues for tokens
                                       that pass (used by the GitHub workflow)

Each run paper-trades five strategies side by side: "main" (the filters in
[filters]), "early" (young tokens bought on a pullback, see [early] and
screener/early.py), "convergence" (3+ proven traders buying the same
token, see [convergence] and screener/convergence.py; needs a free Helius
API key in the HELIUS_API_KEY environment variable), "news" (official
news about established coins, see [news] and screener/news.py; a free
CoinGecko key in COINGECKO_API_KEY is recommended; an Anthropic key in
CLAUDE_API_KEY adds an AI second opinion on its headlines), and "robinhood"
(graduated memecoins on Robinhood Chain, see [robinhood] and
screener/robinhood.py). Compare them with `python compare.py`.

This program is READ-ONLY. It never connects to a wallet or exchange, never
asks for keys or seed phrases, and never places a real order.
"""

import argparse
import json
import os
import sys

from screener.api import ApiError, PublicApi, RateLimited
from screener.filters import (best_pair, current_prices, evaluate,  # noqa: F401
                              find_candidates, format_report, market_checks)
from screener.convergence import ConvergenceStrategy
from screener.early import EarlyStrategy
from screener.github_issues import GitHubIssues, issue_details, sync
from screener.health import (SERVER_PUSH_BRANCH, SERVER_PUSH_FILE, record_health,
                             record_server_push)
from screener.backdrop import MarketBackdrop
from screener.btc import BtcTrend
from screener.jupiter import JupiterOrganic
from screener.news import NewsHttp, NewsStrategy
from screener.paper_trader import PaperTrader, now_utc
from screener.robinhood import RobinhoodHttp, RobinhoodStrategy
from screener.settings import HERE, load_config  # noqa: F401  (others import them from here)

LINE = "=" * 78

# Exit code for "rate limited, run skipped" (EX_TEMPFAIL). The GitHub workflow
# treats it as a skipped run, not a failure, and saves nothing.
EXIT_RATE_LIMITED = 75


def screen(api, cfg, out):
    """Find new tokens and run every check on them. Network only: this never
    touches the paper positions or the journal."""
    f = cfg["filters"]
    addresses = find_candidates(api.latest_profiles(), api.latest_boosts())
    out(f"Found {len(addresses)} Solana candidates in DexScreener's latest profiles + boosts.\n")
    pairs = api.pairs_for_tokens(addresses) if addresses else []

    results = []
    for addr in addresses:
        pair = best_pair(pairs, addr, f["allowed_dexes"])
        market_ok = all(c.status == "PASS" for c in market_checks(pair, f))
        skip = cfg["api"]["skip_safety_if_market_fails"] and not market_ok
        report = None
        if not skip:
            try:
                report = api.rugcheck_report(addr)
            except RateLimited:
                raise  # skip the whole run rather than screen with gaps
            except ApiError as exc:
                out(f"  (RugCheck failed for {addr}: {exc})")
        result = evaluate(addr, pair, report, f, safety_skipped=skip)
        results.append(result)
        out(format_report(result))
        out("")
    return results


def record_schedule(data_folder, every, now, out=print):
    """Remember when the workflow schedule changed, in data/schedule.json.
    Adds an entry the first time a run happens with a new interval."""
    path = os.path.join(data_folder, "schedule.json")
    data = {"history": []}
    if os.path.exists(path):
        with open(path) as fh:
            data = json.load(fh)
    history = data.setdefault("history", [])
    if history and history[-1]["every_minutes"] == every:
        return
    history.append({"every_minutes": every, "since": now.isoformat()})
    os.makedirs(data_folder, exist_ok=True)
    with open(path, "w") as fh:
        json.dump(data, fh, indent=2)
    out(f"\n(Schedule change recorded: every {every} minutes since {now:%Y-%m-%d %H:%M} UTC)")


def run(api, cfg, data_folder, out=print, issues=None, helius_key=None, rpc_factory=None,
        news_http=None, coingecko_key=None, robinhood_http=None, jupiter=None,
        ai_key=None, ai_client=None):
    f, pt = cfg["filters"], cfg["paper_trading"]
    trader = PaperTrader(pt, data_folder)
    # Jupiter's organic score at each buy, for entries.csv (logging only; the
    # news strategy's coins aren't Solana tokens, so it has none).
    trader.organic = jupiter
    # A stopped main ([main] stopped = true) screens nothing and buys nothing:
    # it only sells the positions it still holds, under its normal exits.
    main_stopped = bool(cfg.get("main", {}).get("stopped"))
    trader.buying = not main_stopped

    # Fetch everything from the internet BEFORE changing any paper trades, so
    # a failed or rate-limited run leaves positions and journal untouched.
    prices = current_prices(api, trader.open_positions, f["allowed_dexes"])
    screen_lines = []
    results = [] if main_stopped else screen(api, cfg, screen_lines.append)

    # The "early" strategy fetches its own data. If that fails (including a
    # rate limit from one of its sources), only the early strategy skips this
    # run; the main strategy carries on as normal.
    early, early_plan, early_skipped = None, None, None
    if cfg.get("early", {}).get("enabled"):
        early = EarlyStrategy(cfg, data_folder)
        early.trader.organic = jupiter
        if cfg["early"].get("stopped"):
            # No new buys; it only runs while it still holds a position.
            early.trader.buying = False
            if not early.trader.open_positions:
                early = None
    if early:
        try:
            early_plan = early.fetch(api)
        except ApiError as exc:
            early_skipped = f"{exc}"

    # Same for "convergence". Its Helius credit count is saved even when a
    # later step of its own fails (see ConvergenceStrategy.fetch).
    conv, conv_plan, conv_skipped = None, None, None
    if cfg.get("convergence", {}).get("enabled"):
        conv = ConvergenceStrategy(cfg, data_folder, helius_key, rpc_factory)
        conv.trader.organic = jupiter
        try:
            conv_plan = conv.fetch(api)
        except ApiError as exc:
            conv_skipped = f"{exc}"

    # And "news" (official news about established coins). It only runs when
    # given a way to read the web (news_http): main() passes the real one,
    # the demo a fake one.
    news, news_plan, news_skipped = None, None, None
    if cfg.get("news", {}).get("enabled") and news_http is not None:
        news = NewsStrategy(cfg, data_folder, news_http, coingecko_key, ai_key, ai_client)
        try:
            news_plan = news.fetch()
        except ApiError as exc:
            news_skipped = f"{exc}"

    # And "robinhood" (graduated memecoins on Robinhood Chain). Like news, it
    # only runs when given a way to read the web (main() passes the real one).
    rh, rh_plan, rh_skipped = None, None, None
    if cfg.get("robinhood", {}).get("enabled") and robinhood_http is not None:
        rh = RobinhoodStrategy(cfg, data_folder, robinhood_http)
        if cfg["robinhood"].get("stopped"):
            # No new buys. Unlike the other stopped strategies it keeps running its
            # discovery and checks: they write candidates.csv (the records).
            rh.trader.buying = False
    if rh:
        try:
            rh_plan = rh.fetch()
        except ApiError as exc:
            rh_skipped = f"{exc}"
        except Exception as exc:  # the newest strategy: a bug there mustn't stop the others
            rh_skipped = f"unexpected error: {exc!r}"[:300]

    # ---- Step 1: check the pretend trades we already hold ----
    out(LINE)
    out(f"STEP 1: Updating {len(trader.open_positions)} open paper position(s)")
    out(LINE)
    for s in trader.update(prices):
        out(f"  SELL {s['symbol']:<10} {s['reason']:<45} P&L ${s['pnl_usd']:+.2f}")
        if s["closed"] and s["position"].get("issue_details"):
            # Its GitHub issue gets the result comment and is closed below.
            trader.state.setdefault("issues_to_close", []).append(s["position"])
    for pos in trader.open_positions:
        if pos["address"] not in prices:
            out(f"  (no price for {pos['symbol']} this run - will retry next time)")
    trader.save()

    # ---- Step 2: new tokens and their PASS/FAIL report ----
    out("")
    out(LINE)
    out("STEP 2: Screening new tokens")
    out(LINE)
    if main_stopped:
        out("  The main strategy is stopped ([main] stopped = true): no screening, no new "
            "buys. Its open positions finish under their normal exits.")
    for line in screen_lines:
        out(line)

    # ---- Step 3: pretend-buy anything that passed everything ----
    out(LINE)
    out("STEP 3: Paper buys")
    out(LINE)
    passed = [r for r in results if r.passed]
    if main_stopped:
        out("  None: the main strategy is stopped.")
    elif not passed:
        out("  No token passed every filter this run, so nothing was bought.")
    for r in passed:
        pos = trader.buy(r)
        if pos:
            out(f"  BUY  {r.symbol:<10} ${pt['buy_amount_usd']} at ${r.price:.10g}")
        else:
            out(f"  skip {r.symbol:<10} already bought before")
            pos = trader.position(r.address)  # still held: it can get an issue too
        if pos and not pos.get("issue_details"):
            pos["issue_details"] = issue_details(r, now_utc())
    trader.save()

    # ---- Step 4: GitHub issues for tokens that passed ----
    if issues:
        out("")
        out(LINE)
        out("STEP 4: GitHub issues")
        out(LINE)
        sync(issues, trader, pt, cfg["github_issues"]["note"], out)
        trader.save()

    # ---- Step 5: the "early" strategy ----
    if early:
        out("")
        out(LINE)
        out("STEP 5: Early strategy (young tokens, pullback entry)")
        out(LINE)
        if early_skipped:
            out(f"  Skipped this run, nothing changed: {early_skipped}")
        else:
            early.apply(early_plan, issue_details, out)
            if issues:
                out("")
                out("  GitHub issues (early):")
                sync(issues, early.trader, early.pt, cfg["github_issues"]["note"], out,
                     strategy="early")
                early.trader.save()

    # ---- Step 6: the "convergence" strategy ----
    if conv:
        out("")
        out(LINE)
        out("STEP 6: Convergence strategy (3+ proven traders buying the same token)")
        out(LINE)
        if conv_skipped:
            out(f"  Skipped this run, nothing changed: {conv_skipped}")
        else:
            conv.apply(conv_plan, out)

    # ---- Step 7: the "news" strategy ----
    if news:
        out("")
        out(LINE)
        out("STEP 7: News strategy (official news about established coins)")
        out(LINE)
        if news_skipped:
            out(f"  Skipped this run, nothing changed: {news_skipped}")
        else:
            news.apply(news_plan, issue_details, out)
            if issues:
                out("")
                out("  GitHub issues (news):")
                sync(issues, news.trader, news.pt, cfg["github_issues"]["note"], out,
                     strategy="news")
                news.trader.save()

    # ---- Step 8: the "robinhood" strategy ----
    if rh:
        out("")
        out(LINE)
        out("STEP 8: Robinhood strategy (graduated Robinhood Chain memecoins)")
        out(LINE)
        if rh_skipped:
            out(f"  Skipped this run, nothing changed: {rh_skipped}")
        else:
            rh.apply(rh_plan, out)
            if issues:
                out("")
                out("  GitHub issues (robinhood):")
                sync(issues, rh.trader, rh.pt, cfg["github_issues"]["note"], out,
                     strategy="robinhood")
                rh.trader.save()

    # ---- Summary ----
    out("")
    out(LINE)
    out("SUMMARY (main strategy)" + ("  - stopped: no new buys" if main_stopped else ""))
    out(LINE)
    out(f"  Tokens checked: {len(results)}   passed: {len(passed)}   "
        f"failed: {len(results) - len(passed)}")
    out(f"  Open paper positions: {len(trader.open_positions)}")
    for pos in trader.open_positions:
        change = (pos["last_price"] / pos["entry_price"] - 1) * 100
        out(f"    {pos['symbol']:<10} entry ${pos['entry_price']:.10g}  now {change:+.1f}%  "
            f"holding {pos['remaining_fraction'] * 100:.0f}%")
    out(f"  Total realized paper P&L: ${trader.state['running_total_pnl_usd']:+.2f}")
    out(f"  Journal: {trader.journal_path}")
    if early:
        et = early.trader
        out("")
        out("SUMMARY (early strategy)" + ("  - skipped this run" if early_skipped else "")
            + ("  - stopped: no new buys" if cfg["early"].get("stopped") else ""))
        out(f"  Open paper positions: {len(et.open_positions)}")
        for pos in et.open_positions:
            change = (pos["last_price"] / pos["entry_price"] - 1) * 100
            out(f"    {pos['symbol']:<10} entry ${pos['entry_price']:.10g}  now {change:+.1f}%  "
                f"holding {pos['remaining_fraction'] * 100:.0f}%")
        out(f"  Total realized paper P&L: ${et.state['running_total_pnl_usd']:+.2f}")
        out(f"  Journal: {et.journal_path}")
    if conv:
        ct = conv.trader
        out("")
        out("SUMMARY (convergence strategy)" + ("  - skipped this run" if conv_skipped else "")
            + ("  - stopped: no new buys" if cfg["convergence"].get("stopped") else ""))
        out(f"  Open paper positions: {len(ct.open_positions)}")
        for pos in ct.open_positions:
            change = (pos["last_price"] / pos["entry_price"] - 1) * 100
            out(f"    {pos['symbol']:<10} entry ${pos['entry_price']:.10g}  now {change:+.1f}%  "
                f"holding {pos['remaining_fraction'] * 100:.0f}%")
        out(f"  Total realized paper P&L: ${ct.state['running_total_pnl_usd']:+.2f}")
        out(f"  Journal: {ct.journal_path}")
    if news:
        nt = news.trader
        out("")
        out("SUMMARY (news strategy)" + ("  - skipped this run" if news_skipped else ""))
        out(f"  Open paper positions: {len(nt.open_positions)}")
        for pos in nt.open_positions:
            change = (pos["last_price"] / pos["entry_price"] - 1) * 100
            out(f"    {pos['symbol']:<10} entry ${pos['entry_price']:.10g}  now {change:+.1f}%  "
                f"holding {pos['remaining_fraction'] * 100:.0f}%")
        out(f"  Total realized paper P&L: ${nt.state['running_total_pnl_usd']:+.2f}")
        out(f"  Journal: {nt.journal_path}")
        out(f"  Candidates: {news.candidates_path}")
    if rh:
        rt = rh.trader
        out("")
        out("SUMMARY (robinhood strategy)" + ("  - skipped this run" if rh_skipped else "")
            + ("  - stopped: no new buys" if cfg["robinhood"].get("stopped") else ""))
        out(f"  Open paper positions: {len(rt.open_positions)}")
        for pos in rt.open_positions:
            change = (pos["last_price"] / pos["entry_price"] - 1) * 100
            out(f"    {pos['symbol']:<10} entry ${pos['entry_price']:.10g}  now {change:+.1f}%  "
                f"holding {pos['remaining_fraction'] * 100:.0f}%")
        out(f"  Total realized paper P&L: ${rt.state['running_total_pnl_usd']:+.2f}")
        out(f"  Journal: {rt.journal_path}")
        out(f"  Candidates: {rh.candidates_path}")
    # For the health section of the daily comparison: which strategies ran
    # fine this run, and why any were skipped.
    outcomes = {"main": None}
    for name, ran, skipped in (("early", early, early_skipped), ("convergence", conv, conv_skipped),
                               ("news", news, news_skipped), ("robinhood", rh, rh_skipped)):
        if ran:
            outcomes[name] = skipped
    record_health(data_folder, now_utc(), outcomes)
    if cfg.get("schedule"):
        record_schedule(data_folder, cfg["schedule"]["run_every_minutes"], now_utc(), out)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--demo", action="store_true",
                        help="use made-up example data instead of the internet")
    parser.add_argument("--github-issues", action="store_true",
                        help="open a GitHub issue for each token that passes, and close it "
                             "when the paper position closes (needs GITHUB_TOKEN and "
                             "GITHUB_REPOSITORY, which GitHub Actions provides)")
    args = parser.parse_args()
    cfg = load_config()

    issues = None
    if args.github_issues and not args.demo:
        token, repo = os.environ.get("GITHUB_TOKEN"), os.environ.get("GITHUB_REPOSITORY")
        if token and repo:
            issues = GitHubIssues(token, repo, cfg["github_issues"]["label"])
        else:
            print("--github-issues needs GITHUB_TOKEN and GITHUB_REPOSITORY; "
                  "skipping GitHub issues.\n")

    helius_key, rpc_factory = os.environ.get("HELIUS_API_KEY") or None, None
    coingecko_key = os.environ.get("COINGECKO_API_KEY") or None
    ai_key, ai_client = os.environ.get("CLAUDE_API_KEY") or None, None
    if args.demo:
        from screener.demo import DemoApi, DemoClaude, DemoNewsHttp, demo_rpc_factory
        print("*** DEMO MODE: all tokens, wallets, news and prices below are MADE UP. ***\n")
        api, folder = DemoApi(), os.path.join(HERE, "demo_data")
        helius_key, rpc_factory = None, demo_rpc_factory()
        news_http, coingecko_key = DemoNewsHttp(), None
        ai_key, ai_client = None, DemoClaude()   # made-up AI verdicts, no API call
        robinhood_http = None   # no made-up Robinhood Chain data: skipped in the demo
        jupiter = None          # no Jupiter lookups in the demo: those columns stay blank
    else:
        api = PublicApi(cfg["api"]["timeout_seconds"], cfg["api"]["rugcheck_delay_seconds"])
        folder = os.path.join(HERE, cfg["files"]["data_folder"])
        news_http = NewsHttp(cfg["api"]["timeout_seconds"])
        robinhood_http = (RobinhoodHttp.from_config(cfg["robinhood"], cfg["api"]["timeout_seconds"])
                          if cfg.get("robinhood", {}).get("enabled") else None)
        jupiter = JupiterOrganic()
        # Bitcoin's trend in every paper buy's entries.csv row (logging only).
        PaperTrader.market = BtcTrend(coingecko_key)
        # BTC/ETH/SOL moves from Binance's public data, no key (logging only).
        PaperTrader.backdrop = MarketBackdrop(os.path.join(folder, "backdrop_cache.json"))

    if issues is not None:
        # The server's push status (deploy/push_results.sh), into data/health.json for the
        # daily comparison: never stops the run.
        try:
            record_server_push(folder, issues.file_json(SERVER_PUSH_FILE, SERVER_PUSH_BRANCH),
                               now_utc())
        except Exception as exc:
            print(f"(server push status not read: {str(exc)[:120]})\n")

    try:
        run(api, cfg, folder, issues=issues, helius_key=helius_key, rpc_factory=rpc_factory,
            news_http=news_http, coingecko_key=coingecko_key, robinhood_http=robinhood_http,
            jupiter=jupiter, ai_key=ai_key, ai_client=ai_client)
    except RateLimited as exc:
        print(f"\nRate limited: {exc}")
        print("Skipping this run. Nothing was traded; try again later.")
        return EXIT_RATE_LIMITED
    except ApiError as exc:
        print(f"\nCould not get data: {exc}")
        print("Check your internet connection and try again. Nothing was traded.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
