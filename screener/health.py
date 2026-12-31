"""Is everything running? The health section at the top of the daily comparison.

Sources:
  - data/health.json, written by every scheduled run (run.py): when each
    strategy last ran without being skipped, and its last error;
  - GitHub's Actions API: failed "Paper trading run" runs in the last 24
    hours, and the last successful one;
  - GitHub's commits API (or data/launch/stats.json): the launch bot's last
    push from your server;
  - data/main-1min/health.json and the commits API: the main (1 min)
    strategy's last good run, its requests per hour, and its last push;
  - data/market/health.json: the once-a-minute BTC/ETH/SOL price log;
  - the strategies' own files: convergence's tracked wallets and Helius
    pause, the news strategy's source status, the robinhood strategy's data
    sources (GeckoTerminal, DexScreener, GoPlus, the Robinhood Chain RPC).

Read-only: nothing here trades or changes any setting.
"""

import json
import os
import statistics
from datetime import datetime, timedelta, timezone

OK, WARN, INFO = "✅", "⚠️", "ℹ️"
FAILED = ("failure", "timed_out", "startup_failure")
GITHUB_STRATEGIES = ("main", "early", "convergence", "news", "robinhood")


def _utc(text):
    if not text:
        return None
    when = datetime.fromisoformat(str(text).replace("Z", "+00:00"))
    return when if when.tzinfo else when.replace(tzinfo=timezone.utc)


def _news_ai(c, meter, now):
    """(status, detail) for the news strategy's AI check: off, not used yet,
    today's count against the daily limit, or the last error."""
    if not c.get("enabled", True):
        return INFO, "turned off (news.ai.enabled = false)"
    if not meter:
        return INFO, ("not used yet: it runs when there's crypto news, and needs the "
                      "CLAUDE_API_KEY secret")
    if meter.get("off"):
        return INFO, f"not used: {meter['off']}; the rule-based checks decide"
    today = meter.get("day") == now.strftime("%Y-%m-%d")
    calls = meter.get("calls", 0) if today else 0
    detail = f"{calls} of {c['daily_limit']} checks today"
    if meter.get("last_ok"):
        detail += f"; last answer {_utc(meter['last_ok']):%Y-%m-%d %H:%M} UTC"
    error = meter.get("last_error")
    if error and (not meter.get("last_ok") or error[:16] > meter["last_ok"][:16].replace("T", " ")):
        return WARN, f"{detail}; failing: {error[:120]} (the rule-based checks decide)"
    if not meter.get("last_ok"):
        return INFO, detail + "; no answer yet (is the CLAUDE_API_KEY secret set?)"
    if today and calls >= c["daily_limit"]:
        return WARN, detail + ": daily limit reached, the rest of today is rule-based only"
    return OK, detail


def _news_source(src, s, now):
    """(status, detail) for a working news source. A source with nothing new
    for longer than its stale_days (by kind, see screener/news.py) warns: its
    address may have changed, or it was replaced by a page that never
    updates."""
    from screener.news import STALE_DAYS
    if "markets" in s:
        detail = f"{s['markets']} coin(s) listed"
    else:
        detail = f"{s.get('items', 0)} item(s)"
    newest = s.get("newest")
    if not newest:
        return OK, detail + ("; no new listing seen yet" if "markets" in s else "")
    when = _utc(newest)
    days = (now - when).total_seconds() / 86400
    limit = src.get("stale_days", STALE_DAYS.get(src.get("kind", "press"), 14))
    detail += f", newest {when:%Y-%m-%d}"
    if days > limit:
        return WARN, detail + f": nothing new for {days:.0f} days (expected within {limit})"
    return OK, detail


def _load(path):
    if not os.path.exists(path):
        return None
    with open(path) as fh:
        return json.load(fh)


def _ago(when, now):
    minutes = (now - when).total_seconds() / 60
    if minutes < 90:
        return f"{minutes:.0f} min ago"
    if minutes < 48 * 60:
        return f"{minutes / 60:.1f} h ago"
    return f"{minutes / 1440:.1f} days ago"


def _at(when, now):
    return f"{when:%Y-%m-%d %H:%M} UTC ({_ago(when, now)})"


# Runs that count as "the bot ran": GitHub's schedule, and workflow_dispatch
# (started by the server's paper-run trigger, deploy/trigger_paper_run.py, or
# by hand from the Actions tab).
RUN_EVENTS = ("schedule", "workflow_dispatch")


def run_gaps(runs):
    """Minutes between consecutive runs, scheduled or started by the server
    (GitHub starts scheduled runs late, or drops them, when it's busy)."""
    starts = sorted(_utc(r.get("run_started_at") or r.get("created_at"))
                    for r in runs if r.get("event", "schedule") in RUN_EVENTS
                    and (r.get("run_started_at") or r.get("created_at")))
    return [(b - a).total_seconds() / 60 for a, b in zip(starts, starts[1:])]


# ---------------------------------------------------------------------
# Written by every run
# ---------------------------------------------------------------------

def record_health(data_folder, now, outcomes):
    """Save each strategy's outcome this run. `outcomes` maps a strategy name
    to None (ran fine) or the reason it was skipped."""
    path = os.path.join(data_folder, "health.json")
    data = _load(path) or {}
    data["updated"] = now.isoformat()
    strategies = data.setdefault("strategies", {})
    for name, error in outcomes.items():
        s = strategies.setdefault(name, {})
        if error is None:
            s["last_ok"] = now.isoformat()
        else:
            s["last_error"] = str(error)[:200]
            s["error_at"] = now.isoformat()
    os.makedirs(data_folder, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(data, fh, indent=2)
    os.replace(tmp, path)


# The server's push status (deploy/push_results.sh publishes it on this branch, even when GitHub
# refuses the data push itself; deploy/push_status.py says what is in it).
SERVER_PUSH_BRANCH = "server-push-status"
SERVER_PUSH_FILE = "data/server-push-status.json"


def record_server_push(data_folder, status, now):
    """Copy the server's push status (from its branch) into data/health.json ("server_push"),
    with the time it was read. `status` None: nothing published yet, nothing changed."""
    if not isinstance(status, dict):
        return
    path = os.path.join(data_folder, "health.json")
    data = _load(path) or {}
    data["server_push"] = dict(status, read_at=now.isoformat())
    os.makedirs(data_folder, exist_ok=True)
    with open(path + ".tmp", "w") as fh:
        json.dump(data, fh, indent=2)
    os.replace(path + ".tmp", path)


def add_server_push(add, folder, cfg, now):
    """One row: is the server's hourly push getting through? From data/health.json
    "server_push" (the server's own status, copied by the scheduled run). A warning when a push
    has failed since the last good one ("server push blocked since ..., with the reason), or
    when the server has said nothing for longer than [health] launch_stale_hours."""
    name = "server push"
    status = (_load(os.path.join(folder, "health.json")) or {}).get("server_push")
    if not status:
        add(name, INFO, "no status from the server yet (it is published with the next hourly "
            "push after this change reaches the server)")
        return
    late_after = timedelta(hours=cfg.get("health", {}).get("launch_stale_hours", 3))
    updated, last_ok = _utc(status.get("updated")), _utc(status.get("last_ok"))
    blocked = _utc(status.get("blocked_since"))
    ok_text = f"last good push {_at(last_ok, now)}" if last_ok else "no good push recorded yet"
    if blocked:
        detail = (f"server push blocked since {_at(blocked, now)}: "
                  f"{status.get('reason') or 'no reason given'}; {ok_text}; the server's "
                  "results are not reaching GitHub")
        add(name, WARN, detail.replace("|", "/"),
            f"server push blocked since {blocked:%Y-%m-%d %H:%M} UTC: "
            + (status.get("reason") or "no reason given")[:160].replace("|", "/"))
        return
    if updated is None or now - updated > late_after:
        add(name, WARN, f"no status from the server since {_at(updated, now) if updated else 'ever'}"
            f" (older than {late_after.total_seconds() / 3600:.0f} h): is the hourly push "
            f"running?; {ok_text}", "server push: no status from the server for "
            f"{late_after.total_seconds() / 3600:.0f} h")
        return
    add(name, OK, f"last attempt {_at(updated, now)}: {status.get('result', '?')}; {ok_text}")


TIDY_FAILING_DAYS = 3


def add_server_disk(add, folder, cfg, now):
    """One row: the server's disk, from the same status (data/health.json "server_push": "disk"
    and "tidy"). A warning from [health] disk_warn_pct used, urgent from disk_urgent_pct; also a
    warning when the daily tidy-up of .git (deploy/tidy_repo.sh) has not worked for days."""
    name = "server disk"
    status = (_load(os.path.join(folder, "health.json")) or {}).get("server_push") or {}
    disk, tidy = status.get("disk") or {}, status.get("tidy") or {}
    used = disk.get("used_pct")
    if used is None:
        add(name, INFO, "not measured yet (it comes with the hourly push after this change "
            "reaches the server)")
        return

    def gb(n):
        return f"{n / 1024 ** 3:.1f} GB"
    h = cfg.get("health", {})
    warn, urgent = h.get("disk_warn_pct", 80), h.get("disk_urgent_pct", 90)
    detail = f"{used}% used, {gb(disk['free_bytes'])} free of {gb(disk['total_bytes'])}"
    if disk.get("git_bytes") is not None:
        detail += f"; .git {gb(disk['git_bytes'])}"
    detail += f"; measured {_at(_utc(disk['measured_at']), now)}"
    failing = _utc(tidy.get("failing_since"))
    tidy_ok = _utc(tidy.get("last_ok"))
    if failing:
        detail += (f"; daily tidy-up of .git not finished since {_at(failing, now)} "
                   f"({tidy.get('result', '?')})")
    elif tidy_ok:
        detail += f"; .git last tidied {_at(tidy_ok, now)}"
    else:
        detail += "; .git not tidied by the script yet"
    problem = None
    if used >= urgent:
        problem = (f"URGENT: the server's disk is {used}% full ({gb(disk['free_bytes'])} free): "
                   "when it is full, the bots can't save anything")
        detail = "URGENT: " + detail
    elif used >= warn:
        problem = f"the server's disk is {used}% full ({gb(disk['free_bytes'])} free)"
    elif failing and now - failing > timedelta(days=TIDY_FAILING_DAYS):
        problem = (f"the server's daily tidy-up of .git has not worked since "
                   f"{failing:%Y-%m-%d} ({tidy.get('result', '?')}): the disk will fill up")
    add(name, WARN if problem else OK, detail.replace("|", "/"), problem)


# ---------------------------------------------------------------------
# The report
# ---------------------------------------------------------------------

def add_momentum(add, folder, cfg, now, github):
    """One row: the momentum bot's live feed (the last time it was up, from
    its pushed health.json), its disconnects, signals and buys over 24 h
    (stats.json), and its last push. A warning when the feed's last good
    moment or the last push is older than [health] launch_stale_hours."""
    name = "momentum: server"
    sub = cfg["momentum"]["folder"]
    variants = cfg["momentum"].get("variants", [])
    if variants and all(v.get("stopped") for v in variants):
        held = sum(_open_count(os.path.join(folder, sub, v["name"])) for v in variants)
        add(name, INFO, f"stopped (no new buys); {held} open position(s)"
            + (" finishing under the normal exits" if held else ": finished, the momentum-bot "
               "service can be turned off (deploy/LAUNCH_SERVER_SETUP.md, Part I)"))
        return
    late_after = timedelta(hours=cfg.get("health", {}).get("launch_stale_hours", 3))
    data = _load(os.path.join(folder, sub, "health.json")) or {}
    stats = _load(os.path.join(folder, sub, "stats.json")) or {}
    ok = _utc(data.get("last_ok"))
    pushed = None
    if github is not None:
        try:
            pushed = github.last_commit_time(f"data/{sub}")
        except Exception:
            pushed = None
    if not ok:
        add(name, WARN, "no results pushed yet: is it set up (deploy/LAUNCH_SERVER_SETUP.md, "
            "Part I)?", "momentum has never pushed results")
        return
    day = {}
    for hour, counts in stats.items():
        when = _utc(hour.replace(" ", "T"))
        if when and now - when <= timedelta(hours=24):
            for key, n in counts.items():
                day[key] = day.get(key, 0) + n
    signals = sum(n for k, n in day.items() if k.endswith(": signals"))
    buys = sum(n for k, n in day.items() if k.endswith(": buys"))
    # The hours the bot counted in (it may have started less than 24 h ago).
    hours = sum(1 for hour in stats if (when := _utc(hour.replace(" ", "T")))
                and now - when <= timedelta(hours=24)) or 1
    drops = day.get("feed disconnects", 0)
    last_hour = (stats.get(now.strftime("%Y-%m-%d %H:00")) or {}).get("feed disconnects", 0)
    down = day.get("feed down seconds", 0)
    down_pct = 100 * down / (hours * 3600)
    by_endpoint = ", ".join(f"{k.split(': ', 1)[1]} {n}" for k, n in sorted(day.items())
                            if k.startswith("feed disconnects: "))
    detail = (f"feed last up {_at(ok, now)}" + (f" on {data['endpoint']}"
                                               if data.get("endpoint") else "")
              + f"; last 24 h: {drops} disconnect(s) ({drops / hours:.1f} an hour, "
              f"{last_hour} this hour" + (f"; {by_endpoint}" if by_endpoint else "")
              + f"), down {down / 60:.0f} min ({down_pct:.1f}%)"
              + (f", {day['feed endpoint switches']} endpoint switch(es)"
                 if day.get("feed endpoint switches") else "")
              + f", {day.get('launches seen', 0)} launches, {signals} signal(s), {buys} buy(s)")
    if pushed:
        detail += f"; last push {_at(pushed, now)}"
    if data.get("feed_up") is False:
        detail += "; the feed was down at the last save"
    late = now - ok > late_after or (pushed is not None and now - pushed > late_after)
    if late:
        detail += f" (older than {late_after.total_seconds() / 3600:.0f} h)"
    too_down = down_pct > cfg["momentum"].get("max_down_pct", 100)
    if too_down:
        detail += f" (down more than {cfg['momentum']['max_down_pct']:g}% of the time)"
    add(name, WARN if late or too_down else OK, detail)


def add_launch_record(add, folder, cfg, now, github):
    """One row: the early-launch recorder (screener/launch_record.py), from its pushed
    health.json: when the feed was last heard, launches seen in the last hour, rows written
    today (and any skipped by the daily cap), disconnects and gap time. A warning when, at the
    last save, the feed had been silent for more than [launch_record] warn_feed_silent_minutes
    or no row had been written for warn_no_rows_minutes, or when the file itself is older than
    [health] launch_stale_hours (nothing has been pushed)."""
    name = "launch record: server"
    c = cfg["launch_record"]
    data = _load(os.path.join(folder, c.get("folder", "launch-record"), "health.json"))
    if not data:
        add(name, INFO, "no results pushed yet (it starts after the next hourly push, when the "
            "launch-bot service restarts by itself on the new code)")
        return
    saved = _utc(data.get("updated"))
    late_after = timedelta(hours=cfg.get("health", {}).get("launch_stale_hours", 3))
    silent_min = c.get("warn_feed_silent_minutes", 10)
    no_rows_min = c.get("warn_no_rows_minutes", 60)
    silent = data.get("feed_silent_seconds")
    since_row = data.get("since_last_row_seconds")
    problems = []
    if saved is None or now - saved > late_after:
        problems.append(f"nothing saved since {_at(saved, now) if saved else 'ever'} "
                        f"(older than {late_after.total_seconds() / 3600:.0f} h)")
    if silent is None or silent > silent_min * 60:
        problems.append("the feed was silent for more than "
                        f"{silent_min} min at the last save" if silent is not None
                        else "the feed has not been heard yet")
    if since_row is None or since_row > no_rows_min * 60:
        problems.append(f"no row written in the last {no_rows_min} min"
                        if since_row is not None else "no row written yet")
    detail = (f"feed last heard {silent / 60:.0f} min before the last save"
              if silent is not None else "feed not heard yet")
    detail += (f"; {data.get('launches_seen_last_hour', 0)} launch(es) seen in the last hour, "
               f"{data.get('in_flight', 0)} followed; {data.get('rows_written_today', 0)} row(s) "
               f"written today")
    skipped = data.get("rows_skipped_by_cap_today", 0)
    if skipped:
        detail += (f", {skipped} qualified row(s) SKIPPED by the daily cap of "
                   f"{data.get('max_rows_per_day', '?')} (the 2% sample is still written)")
    detail += (f"; {data.get('feed_disconnects_today', 0)} disconnect(s) today, "
               f"{data.get('gap_seconds_today', 0) / 60:.1f} min of gaps")
    if saved:
        detail += f"; saved {_at(saved, now)}"
    if problems:
        detail += " (" + "; ".join(problems) + ")"
    add(name, WARN if problems else OK, detail,
        "launch record: " + "; ".join(problems) if problems else None)


def add_launch_feed_format(add, folder, cfg, now):
    """One row: "launch record: feed format", from the recorder's pushed health.json
    ("feed_counts": per UTC hour, the creations and trades the feed sent and the messages that
    could not be decoded). Shows the last 24 hours' creations per hour (median and lowest),
    trades per hour and the undecoded messages. A warning when the last FULL hour's creations
    are below warn_creations_below_pct_of_median of the median, or when more than
    warn_undecoded_above_pct of that hour's messages could not be decoded (the hour in
    progress is too short to judge). The hour is taken relative to when the file was saved."""
    name = "launch record: feed format"
    c = cfg["launch_record"]
    data = _load(os.path.join(folder, c.get("folder", "launch-record"), "health.json"))
    counts = (data or {}).get("feed_counts")
    saved = _utc((data or {}).get("updated"))
    if not counts or saved is None:
        add(name, INFO, "no feed counts pushed yet (they start with the next recorder save)")
        return
    this_hour = saved.strftime("%Y-%m-%dT%H")
    last_full = (saved - timedelta(hours=1)).strftime("%Y-%m-%dT%H")
    full = {k: v for k, v in counts.items() if k < this_hour}
    if last_full not in full:
        full[last_full] = {}                 # nothing came in that hour (or the recorder was down)
    creations = [v.get("creations", 0) for _, v in sorted(full.items())]
    trades = [v.get("trades", 0) for _, v in sorted(full.items())]
    latest = full[last_full]
    median = statistics.median(creations)
    undecoded, messages = latest.get("undecoded", 0), latest.get("messages", 0)
    below = c.get("warn_creations_below_pct_of_median", 50)
    above = c.get("warn_undecoded_above_pct", 5)
    problems = []
    if len(creations) >= 3 and median > 0 and latest.get("creations", 0) < median * below / 100:
        problems.append(f"creations in the last full hour ({latest.get('creations', 0)}) are "
                        f"below {below:g}% of the 24 h median ({median:g})")
    if messages and undecoded > messages * above / 100:
        problems.append(f"{undecoded} of {messages} message(s) in the last full hour could not "
                        f"be decoded (more than {above:g}%)")
    share = f" ({100 * undecoded / messages:.1f}%)" if messages else ""
    detail = (f"last {len(full)} full hour(s): launch creations per hour median {median:g}, "
              f"lowest {min(creations)}; trades per hour median {statistics.median(trades):g}; "
              f"last full hour ({last_full[11:]}:00 UTC): {latest.get('creations', 0)} creation(s), "
              f"{latest.get('trades', 0)} trade(s), {undecoded} of {messages} message(s) "
              f"undecoded{share}")
    if problems:
        detail += " (" + "; ".join(problems) + ")"
    add(name, WARN if problems else OK, detail,
        "launch record feed format: " + "; ".join(problems) if problems else None)


def add_launch_endpoints(add, folder, cfg, now):
    """One row: "launch record: endpoints", from the recorder's pushed health.json
    ("endpoints"): for each feed endpoint over the last 24 hours, its connection attempts, how
    many connected, its most common failure (an HTTP status or close code) and the average
    seconds a connection stayed up. Information only: no limit here."""
    name = "launch record: endpoints"
    c = cfg["launch_record"]
    data = _load(os.path.join(folder, c.get("folder", "launch-record"), "health.json"))
    endpoints = (data or {}).get("endpoints")
    if not endpoints:
        add(name, INFO, "no endpoint statistics pushed yet (they start with the next recorder save)")
        return
    parts = []
    for host, e in sorted(endpoints.items()):
        attempts, ok = e.get("attempts", 0), e.get("successes", 0)
        text = f"{host}: {ok} of {attempts} attempt(s) connected"
        if e.get("top_failure"):
            text += (f", most common failure {e['top_failure']} "
                     f"({e.get('top_failure_count', 0)} of {e.get('failures', 0)})")
        else:
            text += ", no failures"
        avg = e.get("avg_connected_seconds")
        text += (f", connections lasted {avg:g} s on average" if avg is not None
                 else ", no connection has ended yet")
        parts.append(text)
    add(name, OK, "last 24 h: " + "; ".join(parts).replace("|", "/"))


def add_viral(add, folder, cfg, now):
    """One row: the viral experiment (screener/viral.py, inside the launch recorder), from its
    pushed health.json: launches recorded and tokens flagged in the last hour, tokens watched
    now, DexScreener checks, and the paper version's open positions. A warning when the file is
    older than [health] launch_stale_hours, or when tokens are watched but no DexScreener check
    has worked for 15 minutes at the last save."""
    name = "viral: server"
    c = cfg["viral"]
    data = _load(os.path.join(folder, c.get("folder", "viral"), "health.json"))
    if not data:
        add(name, INFO, "no results pushed yet (it starts with the launch recorder after the next "
            "hourly push)")
        return
    saved = _utc(data.get("updated"))
    late_after = timedelta(hours=cfg.get("health", {}).get("launch_stale_hours", 3))
    h = data.get("last_hour") or {}
    problems = []
    if saved is None or now - saved > late_after:
        problems.append(f"nothing saved since {_at(saved, now) if saved else 'ever'} "
                        f"(older than {late_after.total_seconds() / 3600:.0f} h)")
    checked = _utc(data.get("last_check_ok"))
    if data.get("watched_now") and saved and (checked is None
                                              or saved - checked > timedelta(minutes=15)):
        problems.append("tokens are watched but no DexScreener check worked in the last 15 min")
    stopped = {v["name"] for v in c.get("versions", []) if v.get("stopped")}
    opened = ", ".join(f"{v}: {s.get('open', 0)} open"
                       + (" (stopped: no new buys)" if v in stopped else "") for v, s in
                       sorted((data.get("versions") or {}).items()))
    detail = (f"last hour: {h.get('launches', 0)} launch(es) recorded, "
              f"{h.get('flags_name_burst', 0)} flagged by name_burst, "
              f"{h.get('flags_watchlist', 0)} by watchlist_match, "
              f"{h.get('flags_post_match', 0)} by post_match "
              f"({h.get('post_match_dropped', 0)} dropped by the cap), {h.get('checks', 0)} check(s) "
              f"({h.get('check_errors', 0)} failed), {h.get('buys', 0)} buy(s); "
              f"{data.get('watched_now', 0)} token(s) watched now; {opened or 'no version'}")
    if not data.get("first_of_name_known"):
        detail += "; first-of-name not known yet (under 24 h of name memory)"
    if saved:
        detail += f"; saved {_at(saved, now)}"
    if problems:
        detail += " (" + "; ".join(problems) + ")"
    add(name, WARN if problems else OK, detail, "viral: " + "; ".join(problems) if problems else None)


def add_main_1min(add, folder, cfg, now, github):
    """One row: the main (1 min) strategy's last good run (from its pushed
    health.json), runs and requests per hour over the last 24 h, and its
    last push. A warning when the last good run or the last push is older
    than [health] launch_stale_hours (it pushes about once an hour), or it
    was skipped since."""
    name = "main (1 min): server"
    late_after = timedelta(hours=cfg.get("health", {}).get("launch_stale_hours", 3))
    data = _load(os.path.join(folder, cfg["main_1min"]["folder"], "health.json")) or {}
    ok, err_at = _utc(data.get("last_ok")), _utc(data.get("error_at"))
    pushed = None
    if github is not None:
        try:
            pushed = github.last_commit_time(f"data/{cfg['main_1min']['folder']}")
        except Exception:
            pushed = None
    if not ok:
        add(name, WARN, "no results pushed yet: is it set up (deploy/LAUNCH_SERVER_SETUP.md, "
            "Part G)?", "main (1 min) has never pushed results")
        return
    detail = f"last good run {_at(ok, now)}"
    hours = {k: v for k, v in (data.get("calls_per_hour") or {}).items()
             if _utc(k) and now - _utc(k) <= timedelta(hours=24)}
    if hours:
        runs = sum(h.get("runs", 0) for h in hours.values())
        per = {s: max(h.get(s, 0) for h in hours.values()) for s in ("dexscreener", "rugcheck")}
        detail += (f"; {runs} runs in {len(hours)} h; busiest hour: {per['dexscreener']} "
                   f"DexScreener, {per['rugcheck']} RugCheck requests")
    if pushed:
        detail += f"; last push {_at(pushed, now)}"
    broken = err_at and err_at > ok
    if broken:
        detail += f"; skipped since {err_at:%H:%M} UTC: {data.get('last_error', '')[:100]}"
    if data.get("rugcheck_paused_until"):
        detail += f"; RugCheck paused until {data['rugcheck_paused_until'][11:16]} UTC"
    if cfg["main_1min"].get("stopped"):
        held = _open_count(os.path.join(folder, cfg["main_1min"]["folder"]))
        detail += (f"; its own buying is stopped ({held} open position(s) finishing), its "
                   "checks still run for the versions")
    late = now - ok > late_after or (pushed is not None and now - pushed > late_after)
    if late:
        detail += f" (older than {late_after.total_seconds() / 3600:.0f} h)"
    add(name, WARN if (broken or late) else OK, detail)


def _news_source_rows(add, label, cfg, runs_on, sources, now):
    """One row per news source read on GitHub, or on the server."""
    for src in cfg["news"].get("sources") or []:
        if src.get("runs_on", "github") != runs_on:
            continue
        name = src["name"]
        s = sources.get(name)
        if src.get("enabled") is False:
            add(f"{label}: {name}", INFO, f"turned off: {src.get('note', 'enabled = false')}")
        elif not sources:
            continue
        elif s is None:
            add(f"{label}: {name}", INFO, "not checked yet")
        elif not s.get("ok"):
            add(f"{label}: {name}", WARN, f"failing: {s.get('error', 'unknown error')[:120]}")
        else:
            add(f"{label}: {name}", *_news_source(src, s, now))


def add_xposts(add, folder, cfg, now):
    """One row: the X post watcher (xposts_bot.py, recording only), from its pushed
    health.json: posts read today against the daily limit, the estimated cost today and this
    month, the accounts watched, and any credit information X sent. A warning when the file is
    older than [health] launch_stale_hours, when the last request failed, or when the token is
    missing; information when a handle was not found or the daily limit was reached."""
    name = "xposts: server"
    c = cfg["xposts"]
    data = _load(os.path.join(folder, c.get("folder", "xposts"), "health.json"))
    if not data:
        add(name, INFO, "not running yet (deploy/LAUNCH_SERVER_SETUP.md, Part M)")
        return
    saved = _utc(data.get("updated"))
    late_after = timedelta(hours=cfg.get("health", {}).get("launch_stale_hours", 3))
    problems = []
    if saved is None or now - saved > late_after:
        problems.append(f"nothing saved since {_at(saved, now) if saved else 'ever'} "
                        f"(older than {late_after.total_seconds() / 3600:.0f} h)")
    if not data.get("token"):
        problems.append("no X token on the server (Part M, step M2)")
    failed, ok = _utc(data.get("error_at")), _utc(data.get("last_ok"))
    if failed and (ok is None or failed > ok):
        problems.append(f"the last request failed: {data.get('last_error', '?')}")
    today = saved is not None and saved.date() == now.date()
    read = data.get("posts_read_today", 0) if today else 0
    detail = (f"{read} of {data.get('max_posts_per_day', c['max_posts_per_day'])} posts read today"
              f" ({data.get('requests_today', 0) if today else 0} request(s)); estimated cost "
              f"${data.get('estimated_cost_today_usd', 0) if today else 0:.2f} today, "
              f"${data.get('estimated_cost_month_usd', 0):.2f} this month (check the X console "
              f"for the real amount); {len(data.get('accounts_watched') or [])} account(s) watched")
    if data.get("accounts_missing"):
        detail += f"; not found on X: {', '.join('@' + h for h in data['accounts_missing'])}"
    if today and data.get("limit_reached_today"):
        detail += "; the daily limit was reached: no more requests until 00:00 UTC"
    if today and data.get("request_limit_reached_today"):
        detail += "; the daily request limit was reached: no more requests until 00:00 UTC"
    share = data.get("max_posts_per_account_per_day")
    by_account = (data.get("posts_read_today_by_account") or {}) if today else {}
    step = c.get("max_results", 5)
    full = sorted(h for h, n in by_account.items() if share and n + step > share)
    if full:
        detail += f"; daily share used up: {', '.join('@' + h for h in full)}"
    if data.get("cost_headers"):
        detail += f"; X reports: {data['cost_headers']}"
    if c.get("mentions", True):
        m = _load(os.path.join(folder, c.get("folder", "xposts"), "mentions_health.json")) or {}
        d = (m.get("days") or {}).get(f"{now:%Y-%m-%d}") or {}
        detail += (f"; ticker mentions today: {d.get('mentions', 0)} in "
                   f"{d.get('posts_with_mentions', 0)} post(s), {d.get('identified', 0)} "
                   f"identified, {d.get('requests', 0)} DexScreener request(s)"
                   + (f" ({d['errors']} failed)" if d.get("errors") else "")
                   + f", {m.get('following_now', 0)} followed now")
    if saved:
        detail += f"; saved {_at(saved, now)}"
    if problems:
        detail += " (" + "; ".join(problems) + ")"
    add(name, WARN if problems else OK, detail.replace("|", "/"),
        "xposts: " + "; ".join(problems) if problems else None)


def add_market_prices(add, folder, cfg, now):
    """One row: the once-a-minute BTC/ETH/SOL price log (screener/market_prices.py, inside
    launch-bot; recording only), from its pushed data/market/health.json: rows saved and
    failed requests today and yesterday (UTC), and the last price saved. A warning when no
    price was saved for longer than [health] launch_stale_hours."""
    name = "market prices: server"
    from screener.market_prices import FOLDER
    data = _load(os.path.join(folder, FOLDER, "health.json"))
    if not data:
        add(name, INFO, "no prices pushed yet (it starts inside the launch-bot service after "
            "the next hourly push)")
        return
    late_after = timedelta(hours=cfg.get("health", {}).get("launch_stale_hours", 3))
    days = data.get("days") or {}
    parts = []
    for label, day in (("today", now), ("yesterday", now - timedelta(days=1))):
        d = days.get(f"{day:%Y-%m-%d}") or {}
        parts.append(f"{label} {d.get('rows', 0)} row(s), {d.get('failures', 0)} failed")
    last = data.get("last_price") or {}
    priced = _utc(last.get("time_utc", "").replace(" ", "T")) if last.get("time_utc") else None
    if priced:
        coins = ", ".join(f"{k[:3].upper()} ${float(last[k]):,.2f}" for k in
                          ("btc_usd", "eth_usd", "sol_usd") if last.get(k))
        parts.append(f"last price saved {_at(priced, now)}: {coins}")
    else:
        parts.append("no price saved yet")
    if data.get("last_error"):
        parts.append(f"last failure {data.get('error_at', '?')} UTC: {data['last_error'][:80]}")
    problems = []
    if priced is None or now - priced > late_after:
        problems.append(f"no price saved since {_at(priced, now) if priced else 'ever'} "
                        f"(older than {late_after.total_seconds() / 3600:.0f} h)")
    detail = "; ".join(parts)
    if problems:
        detail += " (" + "; ".join(problems) + ")"
    add(name, WARN if problems else OK, detail.replace("|", "/"),
        "market prices: " + "; ".join(problems) if problems else None)


def add_news_listings(add, folder, cfg, now, github):
    """The news listings bot: its last good run (pushed health.json), runs
    and requests per hour over the last 24 h, and its last push; then a row
    per source it reads, and its AI check. A warning when the last good run
    or the last push is older than [health] launch_stale_hours."""
    label = "news (listings)"
    sub = cfg["news_listings"]["folder"]
    late_after = timedelta(hours=cfg.get("health", {}).get("launch_stale_hours", 3))
    data = _load(os.path.join(folder, sub, "health.json")) or {}
    state = _load(os.path.join(folder, sub, "positions.json")) or {}
    ok, err_at = _utc(data.get("last_ok")), _utc(data.get("error_at"))
    pushed = None
    if github is not None:
        try:
            pushed = github.last_commit_time(f"data/{sub}")
        except Exception:
            pushed = None
    if not ok:
        add(f"{label}: server", WARN, "no results pushed yet: is it set up "
            "(deploy/LAUNCH_SERVER_SETUP.md, Part J)?", "news (listings) has never pushed results")
        return
    detail = f"last good run {_at(ok, now)}"
    hours = {k: v for k, v in (data.get("calls_per_hour") or {}).items()
             if _utc(k) and now - _utc(k) <= timedelta(hours=24)}
    if hours:
        runs = sum(h.get("runs", 0) for h in hours.values())
        gecko = sum(h.get("coingecko.com", 0) for h in hours.values())
        detail += f"; {runs} runs in {len(hours)} h, {gecko} CoinGecko call(s)"
    if pushed:
        detail += f"; last push {_at(pushed, now)}"
    broken = err_at and err_at > ok
    if broken:
        detail += f"; skipped since {err_at:%H:%M} UTC: {data.get('last_error', '')[:100]}"
    late = now - ok > late_after or (pushed is not None and now - pushed > late_after)
    if late:
        detail += f" (older than {late_after.total_seconds() / 3600:.0f} h)"
    add(f"{label}: server", WARN if (broken or late) else OK, detail)
    _news_source_rows(add, label, cfg, "server", state.get("sources") or {}, now)
    ai_cfg = cfg["news"].get("ai") or {}
    if ai_cfg:
        own = dict(ai_cfg, daily_limit=cfg["news_listings"].get("ai_daily_limit",
                                                                 ai_cfg["daily_limit"]))
        status, detail = _news_ai(own, state.get("ai"), now)
        if status == INFO and data.get("ai_key") is False:
            detail = ("not used: no Claude API key on the server (Part J); the rule-based "
                      "checks decide")
        add(f"{label}: AI check", status, detail)
    _news_listings_fast(add, folder, cfg, now, late_after)


def _news_listings_fast(add, folder, cfg, now, late_after):
    """news (listings) fast: its rules and open positions. A warning when a
    position is still open well past its time limit (the hourly push allowed
    for)."""
    fast = cfg["news_listings"].get("fast") or {}
    if not fast.get("enabled"):
        return
    pt = fast["paper_trading"]
    state = _load(os.path.join(folder, cfg["news_listings"]["folder"], fast["folder"],
                               "positions.json")) or {}
    held = state.get("open_positions") or []
    detail = (f"half at +{pt['take_profit_pct']:g}%, the rest {pt['trailing_stop_pct']:g}% "
              f"below its peak, everything at -{pt['stop_loss_pct']:g}% or after "
              f"{pt['max_hold_hours']:g} h; {len(held)} open")
    checked = _utc(state.get("last_prices"))
    if held and checked:
        detail += f"; prices checked {_at(checked, now)}"
    limit = timedelta(hours=pt["max_hold_hours"]) + late_after
    overdue = [p["symbol"] for p in held if _utc(p.get("entry_time"))
               and now - _utc(p["entry_time"]) > limit]
    if overdue:
        detail += f"; still open past the {pt['max_hold_hours']:g} h limit: {', '.join(overdue)}"
    add(fast.get("label", "news (listings) fast"), WARN if overdue else INFO, detail,
        *([f"news (listings) fast holds {', '.join(overdue)} past its time limit"]
          if overdue else []))


def _open_count(strategy_folder):
    state = _load(os.path.join(strategy_folder, "positions.json")) or {}
    return len(state.get("open_positions") or [])


def add_main_1min_versions(add, folder, cfg, now):
    """One row per paper version of main (1 min): its open positions, and
    over the last 24 h its buys, the tokens it passed on (waiting for more
    passes, or skipped by its extra rules) and Jupiter lookups. Information
    only: the main (1 min) row above says whether the bot is running."""
    c = cfg["main_1min"]
    data = _load(os.path.join(folder, c["folder"], "health.json")) or {}
    hours = [v for k, v in (data.get("calls_per_hour") or {}).items()
             if _utc(k) and now - _utc(k) <= timedelta(hours=24)]
    jupiter = sum(h.get("jupiter", 0) for h in hours)
    for v in c.get("versions", []):
        if not v.get("enabled", True):
            continue
        name = v.get("label") or f"main (1 min) {v['name']}"
        rules = []
        if v.get("consecutive_passes", 1) > 1:
            rules.append(f"buys after {v['consecutive_passes']} consecutive passes")
        if v.get("max_change_1h_pct") is not None:
            rules.append(f"skips tokens up >{v['max_change_1h_pct']:g}% in 1h")
        if v.get("min_organic_score") is not None:
            rules.append(f"needs organic score {v['min_organic_score']:g}+")
        if v.get("first_pass_only"):
            rules.append("decided once, at a token's first passing minute")
        if v.get("stopped"):
            held = _open_count(os.path.join(folder, v["folder"]))
            add(f"{name}: server", INFO, f"stopped (no new buys); {held} open position(s)"
                + (" finishing under the normal exits" if held else ": finished"))
            continue
        state = (data.get("versions") or {}).get(v["name"])
        if state is None:
            add(f"{name}: server", INFO, f"no results yet ({', '.join(rules)})")
            continue
        n = lambda key: sum(h.get(f"{v['name']} {key}", 0) for h in hours)  # noqa: E731
        detail = (f"{state.get('open', 0)} open; last 24 h: {n('buys')} buy(s)")
        if v.get("consecutive_passes", 1) > 1:
            detail += (f", {n('waiting')} pass(es) counted toward a buy; watching "
                       f"{state.get('watching', 0)} token(s) now")
        if v.get("max_change_1h_pct") is not None or v.get("min_organic_score") is not None:
            detail += f", {n('skipped')} passed main but skipped by its rules"
        if v.get("min_organic_score") is not None:
            detail += f", {jupiter} Jupiter lookup(s) (shared)"
        if v.get("first_pass_only"):
            detail += f"; {state.get('decided', 0)} token(s) decided (kept 14 days)"
        add(f"{name}: server", OK, detail + f" ({', '.join(rules)})")


def add_liquid(add, folder, cfg, now):
    """One row per version of the liquid strategy (it runs inside the main (1 min) bot):
    open positions, and buys over the last 24 h. Information only: the main (1 min) row
    says whether the bot is running."""
    c, lc = cfg["main_1min"], cfg["liquid"]
    data = _load(os.path.join(folder, c["folder"], "health.json")) or {}
    hours = [v for k, v in (data.get("calls_per_hour") or {}).items()
             if _utc(k) and now - _utc(k) <= timedelta(hours=24)]
    base_rule = (f"buys a token's first check when liquidity is at least "
                 f"${lc['min_liquidity_usd']:,.0f}")
    for v in lc.get("versions", []):
        if not v.get("enabled", True):
            continue
        name = v.get("label") or f"main (1 min) liquid {v['name']}"
        own = []
        if v.get("min_pool_age_minutes") is not None:
            own.append(f"pool age at least {v['min_pool_age_minutes']:g} min")
        if v.get("max_price_change_5m_pct") is not None:
            own.append(f"5-minute change at most {v['max_price_change_5m_pct']:g}%")
        if v.get("min_market_cap_usd") is not None:
            own.append(f"market cap at least ${v['min_market_cap_usd']:,.0f}")
        if v.get("min_volume_1h_usd") is not None:
            own.append(f"1-hour volume at least ${v['min_volume_1h_usd']:,.0f}")
        if v.get("min_btc_change_1h_pct") is not None:
            own.append(f"Bitcoin's 1 h change at least {v['min_btc_change_1h_pct']:g}%")
        if v.get("above_btc_change_24h_pct") is not None:
            own.append(f"Bitcoin's 24 h change above {v['above_btc_change_24h_pct']:g}%")
        rule = base_rule + (" and " + ", ".join(own) + " (all needed, no missing value)"
                            if own else "")
        if v.get("stopped"):
            held = _open_count(os.path.join(folder, v["folder"]))
            add(f"{name}: server", INFO, f"stopped (no new buys); {held} open position(s)"
                + (" finishing under the normal exits" if held else ": finished"))
            continue
        state = (data.get("versions") or {}).get(v["name"])
        if state is None:
            add(f"{name}: server", INFO, f"no results yet ({rule})")
            continue
        buys = sum(h.get(f"{v['name']} buys", 0) for h in hours)
        add(f"{name}: server", OK, f"{state.get('open', 0)} open; last 24 h: {buys} buy(s) "
            f"({rule})")


def run_reasons(github, failed, most=20):
    """Why each failed run failed ("no machine", a step name, or
    "unknown"), asking GitHub about the newest `most` of them."""
    ask = getattr(github, "run_failure", None)
    reasons = []
    for i, run in enumerate(failed):
        reason = "unknown"
        if ask is not None and i < most and run.get("id") is not None:
            try:
                reason = ask(run["id"])
            except Exception:  # GitHub down: unknown, never a crash
                reason = "unknown"
        reasons.append(reason)
    return reasons


def health_lines(folder, cfg, now, github=None, found=None):
    """Markdown lines for the health section. `github` is a GitHubIssues
    (or anything with workflow_runs() and last_commit_time()), or None when
    there's no token: those checks then say so instead of guessing.
    `found`: a list that gets one {"check", "detail", "summary"} per problem
    (for the automatic repair issues, repair.py)."""
    h = cfg.get("health", {})
    stale = timedelta(minutes=h.get("stale_minutes", 60))
    rows, problems = [], []

    def add(check, status, detail, problem=None):
        rows.append(f"| {check} | {status} {detail.replace('|', '/')} |")
        if status == WARN:
            problems.append(problem or f"{check}: {detail}")
            if found is not None:
                found.append({"check": check, "detail": detail, "summary": problems[-1]})

    # 1. The scheduled GitHub runs.
    if github is None:
        add("Scheduled runs (last 24h)", WARN, "not checked: no GitHub token",
            "scheduled runs not checked (no GitHub token)")
    else:
        try:
            runs = github.workflow_runs(h.get("workflow", "screener.yml"),
                                        now - timedelta(hours=24))
        except Exception as exc:  # GitHub down: say so, don't break the report
            runs = None
            add("Scheduled runs (last 24h)", WARN, f"couldn't ask GitHub: {str(exc)[:100]}")
        if runs is not None:
            failed = [r for r in runs if r.get("conclusion") in FAILED]
            good = [_utc(r.get("updated_at")) for r in runs if r.get("conclusion") == "success"]
            limit = h.get("max_failed_runs_24h", 0)
            # Runs GitHub never started (no machine was free: GitHub's own
            # trouble) aren't the code's failures; the others say which step.
            why = run_reasons(github, failed)
            never = sum(1 for r in why if r == "no machine")
            steps = {}
            for r in why:
                if r not in ("no machine", "unknown"):
                    steps[r] = steps.get(r, 0) + 1
            real = len(failed) - never
            detail = f"{len(failed)} failed of {len(runs)}"
            if never:
                detail += (f" ({never} never started: GitHub had no machine free, which is "
                           "GitHub's trouble, not the code's)")
            if steps:
                detail += "; failed at " + ", ".join(
                    f'"{name}"' + (f" x{n}" if n > 1 else "") for name, n in steps.items())
            if good:
                detail += f"; last successful run {_at(max(good), now)}"
            else:
                detail += "; no successful run in 24h"
            bad = real > limit or not good or now - max(good) > stale
            add("Scheduled runs (last 24h)", WARN if bad else (INFO if never else OK), detail)
            gaps = run_gaps(runs)
            every = cfg.get("schedule", {}).get("run_every_minutes")
            kinds = [r.get("event", "schedule") for r in runs]
            scheduled, started = kinds.count("schedule"), kinds.count("workflow_dispatch")
            if gaps:
                add("Time between runs (last 24h)", INFO,
                    f"average {sum(gaps) / len(gaps):.1f} min, median "
                    f"{sorted(gaps)[len(gaps) // 2]:.0f} min, longest {max(gaps):.0f} min "
                    f"({len(gaps) + 1} runs: {scheduled} scheduled by GitHub, {started} "
                    "started by the server or by hand"
                    + (f"; the schedule asks for every {every:g} min" if every else "") + ")")
            else:
                add("Time between runs (last 24h)", INFO, "fewer than 2 runs")

    # 2. Each GitHub strategy's last good run (data/health.json).
    record = (_load(os.path.join(folder, "health.json")) or {}).get("strategies", {})
    for name in GITHUB_STRATEGIES:
        if name != "main" and not cfg.get(name, {}).get("enabled"):
            continue
        if cfg.get(name, {}).get("stopped"):
            # Stopped: no new buys; it only runs while it still holds positions.
            held = _open_count(os.path.join(folder, "" if name == "main" else name))
            add(f"{name}: last successful run", INFO,
                f"stopped (no new buys); {held} open position(s)"
                + (" finishing under the normal exits" if held else ": finished")
                + ("; its checks still run, for candidates.csv" if name == "robinhood" else ""))
            continue
        s = record.get(name) or {}
        ok, err_at = _utc(s.get("last_ok")), _utc(s.get("error_at"))
        if not ok:
            add(f"{name}: last successful run", WARN, "never recorded yet",
                f"{name} has no recorded successful run yet")
            continue
        detail = _at(ok, now)
        broken = err_at and err_at > ok
        if broken:
            detail += f"; skipped since {err_at:%H:%M} UTC: {s.get('last_error', '')[:100]}"
        too_old = now - ok > stale
        if too_old:
            detail += f" (older than {stale.total_seconds() / 60:.0f} min)"
        add(f"{name}: last successful run", WARN if (broken or too_old) else OK, detail)

    # 3. Convergence: wallets to follow, and the Helius budget.
    if cfg.get("convergence", {}).get("enabled") and cfg["convergence"].get("stopped"):
        add("convergence: wallets", INFO, "stopped (no new buys): no wallet checks, no list "
            "building, no Helius use except for the open positions' trigger wallets")
    elif cfg.get("convergence", {}).get("enabled"):
        conv = _load(os.path.join(folder, "convergence", "positions.json")) or {}
        c = cfg["convergence"]
        tracked = len(conv.get("tracked") or [])
        detail = f"{tracked} tracked"
        if conv.get("list_updated"):
            detail += f" (list from {conv['list_updated'][:10]})"
        job = conv.get("refresh")
        if job:
            detail += (f"; rebuilding: {len(job['scored'])} scored, {len(job['queue'])} to go"
                       + (f", {len(job['winners'])} winner(s) still to read"
                          if job.get("winners") else ""))
        if not conv.get("helius"):
            add("convergence: wallets", WARN, "not active: is the HELIUS_API_KEY secret set?")
        elif tracked < c["min_wallets"]:
            add("convergence: wallets", WARN,
                detail + f" - fewer than {c['min_wallets']}, so it can't give a signal")
        else:
            add("convergence: wallets", OK, detail)
        if conv.get("paused_until"):
            add("convergence: Helius", WARN,
                f"paused until {conv['paused_until'][:10]} (credit limit reached)")

    # 4. News sources: one row for each source in config.toml.
    if cfg.get("news", {}).get("enabled"):
        news = _load(os.path.join(folder, "news", "positions.json")) or {}
        sources = news.get("sources") or {}
        if not sources:
            add("news: sources", WARN, "not checked yet")
        # (The sources marked runs_on = "server" are the news listings
        # bot's: their rows are with it, in section 9.)
        _news_source_rows(add, "news", cfg, "github", sources, now)
        ai_cfg = cfg["news"].get("ai") or {}
        if ai_cfg:
            add("news: AI check", *_news_ai(ai_cfg, news.get("ai"), now))

    # 5. The robinhood strategy's data sources (the last run that used each).
    if cfg.get("robinhood", {}).get("enabled"):
        # (also while stopped: its discovery and checks keep running for candidates.csv)
        rh = _load(os.path.join(folder, "robinhood", "positions.json")) or {}
        sources = rh.get("sources") or {}
        for name in ("geckoterminal", "dexscreener", "goplus", "rpc"):
            s = sources.get(name) or {}
            if not s.get("at"):
                add(f"robinhood: {name}", INFO, "not used yet")
                continue
            detail = (f"{s.get('calls', 0)} call(s), {s.get('errors', 0)} failed"
                      + (f", {s['rate_limited']} rate-limited" if s.get("rate_limited") else "")
                      + f" (last used {_at(_utc(s['at']), now)})")
            if name == "geckoterminal" and rh.get("gecko_hours"):
                day = [row for hour, row in rh["gecko_hours"].items()
                       if (when := _utc(hour.replace(" ", "T")))
                       and now - when <= timedelta(hours=24)]
                runs, limited, missed = (sum(r[i] for r in day) for i in range(3))
                detail += (f"; last 24 h: a 429 in {limited} of {runs} run(s), "
                           f"{missed} missed a list")
            if s.get("ok"):
                add(f"robinhood: {name}", OK, detail)
            else:
                add(f"robinhood: {name}", WARN, f"failing: {detail}: "
                    f"{s.get('error', 'unknown error')[:120]}")

    # 6. The launch bot on your server.
    if cfg.get("launch", {}).get("enabled") and cfg["launch"].get("stopped"):
        held = sum(_open_count(os.path.join(folder, "launch", s["name"]))
                   for s in cfg["launch"].get("speeds", []))
        add("launch: server push", INFO, f"stopped (no new buys); {held} open position(s)"
            + (" finishing under the normal exits" if held else
               ": finished, but the launch-bot service must stay on because it runs the "
               "launch recorder" if cfg.get("launch_record", {}).get("enabled") else
               ": finished, the launch-bot service can be turned off "
               "(deploy/LAUNCH_SERVER_SETUP.md, Part K)"))
    elif cfg.get("launch", {}).get("enabled"):
        launch_stale = timedelta(hours=h.get("launch_stale_hours", 3))
        pushed, source = None, ""
        if github is not None:
            try:
                pushed, source = github.last_commit_time("data/launch"), "last push"
            except Exception:
                pushed = None
        if pushed is None:
            stats = _load(os.path.join(folder, "launch", "stats.json")) or {}
            hours = sorted(k for k in stats if k[:2] == "20")
            if hours:
                pushed = _utc(hours[-1] if "T" in hours[-1] else hours[-1].replace(" ", "T"))
                source = "latest hour in stats.json"
        if pushed is None:
            add("launch: server push", WARN, "no results pushed yet: is the server set up "
                "(deploy/LAUNCH_SERVER_SETUP.md)?", "launch bot has never pushed results")
        else:
            late = now - pushed > launch_stale
            detail = f"{source} {_at(pushed, now)}"
            if late:
                detail += f" (older than {launch_stale.total_seconds() / 3600:.0f} h)"
            add("launch: server push", WARN if late else OK, detail)

    # 6b. The server's hourly push itself (it pushes every server strategy's results).
    if cfg.get("launch", {}).get("enabled"):
        add_server_push(add, folder, cfg, now)
        try:
            add_server_disk(add, folder, cfg, now)
        except (AttributeError, KeyError, TypeError, ValueError) as exc:
            add("server disk", WARN, f"unreadable status from the server: {exc!r}"[:160])

    # 7. The main (1 min) strategy on your server, and its paper versions.
    if cfg.get("main_1min", {}).get("enabled"):
        add_main_1min(add, folder, cfg, now, github)
        add_main_1min_versions(add, folder, cfg, now)
        if cfg.get("liquid", {}).get("enabled"):
            add_liquid(add, folder, cfg, now)

    # 8. The momentum strategy on your server.
    if cfg.get("momentum", {}).get("enabled"):
        add_momentum(add, folder, cfg, now, github)

    # 8b. The early-launch recorder on your server (it runs while the launch strategy is stopped).
    if cfg.get("launch_record", {}).get("enabled") and cfg.get("launch", {}).get("stopped"):
        add_launch_record(add, folder, cfg, now, github)
        add_launch_feed_format(add, folder, cfg, now)
        add_launch_endpoints(add, folder, cfg, now)
        if cfg.get("viral", {}).get("enabled"):
            add_viral(add, folder, cfg, now)

    # 9. The news listings bot on your server.
    if cfg.get("news_listings", {}).get("enabled") and cfg.get("news"):
        add_news_listings(add, folder, cfg, now, github)
    if cfg.get("xposts", {}).get("enabled"):
        add_xposts(add, folder, cfg, now)
    # 10. The once-a-minute market price log (inside the launch-bot service).
    if cfg.get("launch", {}).get("enabled"):
        try:
            add_market_prices(add, folder, cfg, now)
        except (ValueError, TypeError, AttributeError, KeyError) as exc:
            add("market prices: server", WARN, f"data/market/health.json unreadable: {exc}"[:160])

    head = [f"### Health ({now:%Y-%m-%d %H:%M} UTC)", ""]
    if problems:
        head += [f"> [!WARNING]\n> **{len(problems)} problem(s) need a look:**"]
        head += [f"> - {p}" for p in problems]
    else:
        head += ["**All checks OK.**"]
    return head + ["", "| Check | Status |", "|---|---|"] + rows + [""]
