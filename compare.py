"""Compare the paper strategies' results, for one day and all time.

How to run it:
    python compare.py                    <- today so far (UTC)
    python compare.py --date yesterday   <- a full day
    python compare.py --date 2026-10-01

With --github-issue (used by the daily GitHub workflow) it also posts the
comparison as an issue labelled "daily-comparison", closing the previous one.
Read-only apart from that: it never trades and never touches a wallet.
"""

import argparse
import os
import sys
from datetime import timedelta

from run import HERE, load_config
from screener.compare import (MARKER, PASS_MARKER, actual_intervals, checklist,
                              helius_lines, liquid_filter_lines, report, schedule_lines,
                              trend_section, viral_lines, paper_pnl_by_token)
from screener.github_issues import GitHubError, GitHubIssues
from screener.health import RUN_EVENTS, health_lines
from screener.swap_quotes import comparison_line as quote_comparison
from screener.xmentions import comparison_line as mention_comparison
from screener.paper_trader import now_utc

LABEL = "daily-comparison"
TITLE = "Daily comparison: {}"


def pick_day(text):
    today = now_utc().date()
    if text in (None, "today"):
        return today.isoformat()
    if text == "yesterday":
        return (today - timedelta(days=1)).isoformat()
    return text


def post_issue(gh, day, body, passed=()):
    """Open the comparison issue for `day` (once) and close older ones.
    An issue already there for that day (found by its title or its marker,
    open or closed) means it was posted: GitHub's schedule and the server's
    backup trigger can both start a run for the same day. `passed`: the
    strategies whose real-money checklist passes; one passing for the first
    time (no earlier issue says so) is named in the title."""
    gh.ensure_label(LABEL, "5319e7", "Daily comparison of the paper strategies")
    base = TITLE.format(day)
    issues = list(gh.issues_with_label())
    already, older = None, []
    for issue in issues:
        title = issue.get("title") or ""
        if title == base or title.startswith(base + " — PASS") \
                or MARKER.format(day) in (issue.get("body") or ""):
            already = issue["number"]
        elif issue.get("state") == "open":
            older.append(issue["number"])
    if already:
        print(f"Comparison for {day} already posted as issue #{already}.")
        return
    first = [name for name in passed
             if not any(PASS_MARKER.format(name) in (i.get("body") or "") for i in issues)]
    title = base + (f" — PASS: {', '.join(first)}" if first else "")
    number = gh.create(title, body)
    print(f"Posted comparison as issue #{number}" + (f" ({title})" if first else "") + ".")
    for n in older:
        gh.close(n)


def stopped(cfg, name):
    """True for a strategy with stopped = true in config.toml: no new buys,
    its last positions finishing under their exits."""
    if name in ("main", "early", "robinhood", "convergence"):
        return bool(cfg.get(name, {}).get("stopped"))
    if name == "main (1 min)":
        return bool(cfg.get("main_1min", {}).get("stopped"))
    for v in cfg.get("main_1min", {}).get("versions", []):
        if name == (v.get("label") or f"main (1 min) {v['name']}"):
            return bool(v.get("stopped"))
    for v in cfg.get("liquid", {}).get("versions", []):
        if name == (v.get("label") or f"main (1 min) liquid {v['name']}"):
            return bool(v.get("stopped"))
    for v in cfg.get("viral", {}).get("versions", []):
        if name == (v.get("label") or f"viral {v['name']}"):
            return bool(v.get("stopped"))
    if name.startswith("launch "):
        return bool(cfg.get("launch", {}).get("stopped"))
    if name.startswith("momentum "):
        return any(v.get("stopped") for v in cfg.get("momentum", {}).get("variants", [])
                   if name == f"momentum {v['name']}")
    return False


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--date", default="today",
                        help="'today' (default), 'yesterday' or YYYY-MM-DD, in UTC")
    parser.add_argument("--github-issue", action="store_true",
                        help="also post it as a GitHub issue (needs GITHUB_TOKEN and "
                             "GITHUB_REPOSITORY, which GitHub Actions provides)")
    args = parser.parse_args()
    cfg = load_config()
    day = pick_day(args.date)

    folder = os.path.join(HERE, cfg["files"]["data_folder"])
    strategies = [("main", folder, cfg["paper_trading"]["round_trip_cost_pct"])]
    if cfg.get("early", {}).get("enabled"):
        strategies.append(("early", os.path.join(folder, "early"),
                           cfg["early"]["paper_trading"]["round_trip_cost_pct"]))
    extra = []
    if cfg.get("convergence", {}).get("enabled"):
        conv = os.path.join(folder, "convergence")
        strategies.append(("convergence", conv,
                           cfg["convergence"]["paper_trading"]["round_trip_cost_pct"]))
    # Health checks that ask GitHub (failed runs, real run intervals, the
    # launch bot's last push) need GITHUB_TOKEN and GITHUB_REPOSITORY; without
    # them they say so.
    token, repo = os.environ.get("GITHUB_TOKEN"), os.environ.get("GITHUB_REPOSITORY")
    gh = GitHubIssues(token, repo, LABEL) if token and repo else None
    # The workflow's schedule change only affected these strategies (news
    # always checks every 15 minutes).
    schedule_path = os.path.join(folder, "schedule.json")
    actual = {}
    if gh is not None:
        workflow = cfg.get("health", {}).get("workflow", "screener.yml")
        try:
            actual = actual_intervals(
                schedule_path, lambda a, b: sum(gh.count_runs(workflow, a, b, event=e)
                                                for e in RUN_EVENTS), now_utc())
        except GitHubError as exc:
            print(f"(Couldn't get the real run intervals from GitHub: {exc})", file=sys.stderr)
    extra += schedule_lines(strategies, schedule_path, actual) + [""]
    if cfg.get("main_1min", {}).get("enabled"):
        # Main's checks every minute, on your server (pushed about once an
        # hour): next to main. Not in the schedule split above, which is
        # about the GitHub schedule.
        strategies.insert(1, ("main (1 min)", os.path.join(folder, cfg["main_1min"]["folder"]),
                              cfg["paper_trading"]["round_trip_cost_pct"]))
        # Its paper versions (extra entry rules, same exits and costs): next to it.
        for i, v in enumerate(v for v in cfg["main_1min"].get("versions", [])
                              if v.get("enabled", True)):
            strategies.insert(2 + i, (v.get("label") or f"main (1 min) {v['name']}",
                                      os.path.join(folder, v["folder"]),
                                      cfg["paper_trading"]["round_trip_cost_pct"]))
        # The liquid strategy (it runs inside the same bot): one column per version.
        if cfg.get("liquid", {}).get("enabled"):
            first = 2 + sum(1 for v in cfg["main_1min"].get("versions", [])
                            if v.get("enabled", True))
            for j, v in enumerate(v for v in cfg["liquid"].get("versions", [])
                                  if v.get("enabled", True)):
                strategies.insert(first + j, (
                    v.get("label") or f"main (1 min) liquid {v['name']}",
                    os.path.join(folder, v["folder"]), cfg["liquid"]["round_trip_cost_pct"]))
            # A version with an entry filter of its own (l5): what each condition skipped.
            from screener.liquid import ENTRY_KEYS as keys
            extra += liquid_filter_lines(
                [(v.get("label") or f"main (1 min) liquid {v['name']}",
                  os.path.join(folder, v["folder"]), {k: v[k] for k in keys if k in v})
                 for v in cfg["liquid"].get("versions", [])
                 if v.get("enabled", True) and any(k in v for k in keys)], day)
            sq = cfg.get("swap_quotes") or {}
            for v in cfg["liquid"].get("versions", []):
                if sq.get("enabled") and v["name"] == sq.get("version"):
                    path = os.path.join(folder, v["folder"])
                    extra += quote_comparison(
                        path, v["name"],
                        cfg["liquid"]["buy_slippage_pct"] + cfg["liquid"]["round_trip_cost_pct"],
                        paper_pnl_by_token(path), cfg["paper_trading"]["buy_amount_usd"])
    if cfg.get("news", {}).get("enabled"):
        strategies.append(("news", os.path.join(folder, "news"),
                           cfg["news"]["paper_trading"]["round_trip_cost_pct"]))
    if cfg.get("news", {}).get("enabled") and cfg.get("news_listings", {}).get("enabled"):
        # The exchange listings, checked every minute on your server (pushed
        # about once an hour), with news's checks, costs and exits: next to news.
        strategies.append(("news (listings)",
                           os.path.join(folder, cfg["news_listings"]["folder"]),
                           cfg["news"]["paper_trading"]["round_trip_cost_pct"]))
        fast = cfg["news_listings"].get("fast") or {}
        if fast.get("enabled"):
            # The same signals at the same moment, exits within hours: next to it.
            strategies.append((fast.get("label", "news (listings) fast"),
                               os.path.join(folder, cfg["news_listings"]["folder"],
                                            fast["folder"]),
                               fast["paper_trading"]["round_trip_cost_pct"]))
    if cfg.get("robinhood", {}).get("enabled"):
        # Open positions are valued after selling costs: slippage plus the
        # higher of the launchpads' pool fees.
        rc = cfg["robinhood"]
        sell_cost = rc["paper_trading"]["slippage_pct"] + max(
            (lp["pool_fee_pct"] for lp in rc["launchpads"]), default=0)
        strategies.append(("robinhood", os.path.join(folder, "robinhood"), sell_cost))
    if cfg.get("launch", {}).get("enabled"):
        # Runs on your own server and pushes here about once an hour.
        lp = cfg["launch"]["paper_trading"]
        for speed in cfg["launch"]["speeds"]:
            sell_cost = lp["bot_fee_pct"] + lp["platform_fee_pct"] + speed["extra_slippage_pct"]
            strategies.append((f"launch {speed['name']}",
                               os.path.join(folder, "launch", speed["name"]), sell_cost))
    if cfg.get("momentum", {}).get("enabled"):
        # Runs on your server too: the launch bot's costs, one column per variant.
        lp, m = cfg["launch"]["paper_trading"], cfg["momentum"]
        speed = next(s for s in cfg["launch"]["speeds"] if s["name"] == m["costs_like_speed"])
        sell_cost = lp["bot_fee_pct"] + lp["platform_fee_pct"] + speed["extra_slippage_pct"]
        for v in m["variants"]:
            strategies.append((f"momentum {v['name']}",
                               os.path.join(folder, m["folder"], v["name"]), sell_cost))
    if cfg.get("viral", {}).get("enabled"):
        # The viral experiment runs inside the launch recorder (your server, pushed hourly).
        vc = cfg["viral"]
        for v in vc.get("versions", []):
            if v.get("enabled", True):
                strategies.append((v.get("label") or f"viral {v['name']}",
                                   os.path.join(folder, v["folder"]), vc["round_trip_cost_pct"]))
        extra += viral_lines(os.path.join(folder, vc.get("folder", "viral")), day,
                             [v.get("label") or f"viral {v['name']}" for v in vc.get("versions", [])
                              if v.get("enabled", True) and v.get("stopped")])
    if cfg.get("xposts", {}).get("enabled") and cfg["xposts"].get("mentions", True):
        # The X post watcher's ticker mentions (your server, pushed hourly; recording only).
        extra += mention_comparison(os.path.join(folder, cfg["xposts"].get("folder", "xposts")),
                                    day)
    if cfg.get("convergence", {}).get("enabled"):
        extra += helius_lines(os.path.join(folder, "convergence"), day,
                              bool(cfg["convergence"].get("stopped")))
    strategies = [(name + (" (stopped)" if stopped(cfg, name) else ""), path, cost)
                  for name, path, cost in strategies]
    health = health_lines(folder, cfg, now_utc(), gh)
    trend_lines, trend_passed = [], []
    if cfg.get("trend", {}).get("enabled"):
        trend_lines, trend_passed = trend_section(os.path.join(folder, "trend"), cfg["trend"])
    body = report(strategies, day, extra, health, trend=trend_lines)
    print(body)

    if args.github_issue:
        if gh is None:
            print("\n--github-issue needs GITHUB_TOKEN and GITHUB_REPOSITORY.")
            return 1
        try:
            post_issue(gh, day, body, [r["name"] for r in checklist(strategies) if r["passed"]]
                       + trend_passed)
        except GitHubError as exc:
            print(f"\nCould not post to GitHub: {exc}")
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
