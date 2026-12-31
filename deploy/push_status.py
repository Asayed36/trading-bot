"""The server push's status, for the daily comparison's health table (deploy/push_results.sh).

    python3 deploy/push_status.py STATUS_FILE RESULT [GIT_ERROR_FILE]
    python3 deploy/push_status.py --tidy STATUS_FILE OUTCOME     (deploy/tidy_repo.sh)

RESULT is "pushed", "nothing new", "blocked" (GitHub refused the push: push protection or another
repository rule) or "failed" (any other failure, e.g. the network). It updates STATUS_FILE
(data/server-push-status.json on the server, never committed to main):

    updated        this attempt (UTC)
    result         RESULT
    last_ok        the last attempt that pushed, or found nothing new to push
    blocked_since  the first failed attempt since then (null while pushes work)
    reason         why the last failed attempt failed: the meaningful lines of git's answer,
                   with every long code-like string (a token address, a secret, an id) cut out,
                   so the status file itself can never look like a secret
    disk           the server's disk now: total_bytes, free_bytes, used_pct (like df: rounded
                   up), git_bytes (what .git takes on the disk), measured_at
    tidy           the daily tidy-up of .git: last_attempt, last_ok, result ("ok", "started",
                   "failed: ..."), failing_since (null while it works)

push_results.sh then publishes the file alone on the branch "server-push-status" (a commit on
top of the main already on GitHub), which a refused data push cannot stop; the scheduled run
copies it into data/health.json ("server_push") and the health table shows it. Standard
library only; it never prints or keeps anything but the status.
"""

import json
import math
import os
import re
import sys
from datetime import datetime, timezone

RESULTS = ("pushed", "nothing new", "blocked", "failed")
# Words that mark the lines of git's answer worth keeping.
KEEP = re.compile(r"GH0\d\d|rule violation|push protection|secret|declined|rejected|denied|"
                  r"path:|error|fatal|could not|unable", re.I)
# A long run of letters and digits (token addresses, keys, ids, hashes): never kept. (File
# paths stay readable: their parts are separated by "/", "-", "_" and ".".)
LONG = re.compile(r"[A-Za-z0-9]{16,}")
# GitHub names the secret type between dashes: "—— VolcEngine Access Key ID ——".
SECRET_TYPE = re.compile(r"^[—–-]{2,}\s*([^—–-]*[A-Za-z][^—–-]*?)\s*[—–-]{2,}$")
URL = re.compile(r"https?://\S+")
REFUSED = re.compile(r"GH0\d\d|repository rule violations|push protection|push declined", re.I)


def scrub(text, limit=400):
    """The meaningful lines of git's answer, one line, without long code-like strings."""
    lines = []
    for raw in (text or "").splitlines():
        line = raw.strip()
        if line.lower().startswith("remote:"):
            line = line[7:].strip()
        kind = SECRET_TYPE.match(line)
        if not line.strip("—–- "):
            continue                       # a rule line of dashes only
        if kind:
            line = f"secret type: {kind.group(1)}"
        else:
            line = line.strip("-—–| ").strip()
            if not line or line.startswith("(?)") or not KEEP.search(line):
                continue
        line = LONG.sub("[…]", URL.sub("[link]", line)).strip()
        if line and line != "[link]" and line not in lines:
            lines.append(line)
    return "; ".join(lines)[:limit] or "no reason given by git"


def refused(text):
    """True when GitHub refused the push by a rule (push protection, a ruleset)."""
    return bool(REFUSED.search(text or ""))


def _size(folder):
    """Bytes the folder takes on the disk (not following links; files that vanish are skipped)."""
    total, todo = 0, [folder]
    while todo:
        try:
            with os.scandir(todo.pop()) as entries:
                for e in entries:
                    try:
                        total += e.stat(follow_symlinks=False).st_blocks * 512
                        if e.is_dir(follow_symlinks=False):
                            todo.append(e.path)
                    except OSError:
                        continue
        except OSError:
            continue
    return total


def disk(root, now):
    """The disk that holds the checkout `root`, and the size of its .git (None: no .git)."""
    s = os.statvfs(root)
    used, free = (s.f_blocks - s.f_bfree) * s.f_frsize, s.f_bavail * s.f_frsize
    git = os.path.join(root, ".git")
    return {"total_bytes": s.f_blocks * s.f_frsize, "free_bytes": free,
            "used_pct": math.ceil(100 * used / (used + free)) if used + free else None,
            "git_bytes": _size(git) if os.path.isdir(git) else None, "measured_at": now}


def _read(path):
    try:
        with open(path) as fh:
            status = json.load(fh)
        return status if isinstance(status, dict) else {}
    except (OSError, ValueError):
        return {}


def _write(path, status):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path + ".tmp", "w") as fh:
        json.dump(status, fh, indent=1, sort_keys=True)
    os.replace(path + ".tmp", path)


def _time(now):
    return (now or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ")


def record_tidy(path, outcome, now=None):
    """What the daily tidy-up did (published with the next push)."""
    now, status = _time(now), _read(path)
    tidy = status.get("tidy") if isinstance(status.get("tidy"), dict) else {}
    tidy.update(last_attempt=now, result=outcome[:80])
    if outcome == "ok":
        tidy.update(last_ok=now, failing_since=None)
    else:                                  # "started" counts until "ok": it may be killed
        tidy["failing_since"] = tidy.get("failing_since") or now
    status["tidy"] = tidy
    _write(path, status)
    return status


def record(path, result, error_text="", now=None):
    if result not in RESULTS:
        raise ValueError(f"result must be one of {', '.join(RESULTS)}")
    now, status = _time(now), _read(path)
    status.update(updated=now, result=result)
    if result in ("pushed", "nothing new"):
        status.update(last_ok=now, blocked_since=None, reason=None)
    else:
        status["blocked_since"] = status.get("blocked_since") or now
        status["reason"] = scrub(error_text)
    try:                                   # STATUS_FILE is <checkout>/data/<name>
        status["disk"] = disk(os.path.dirname(os.path.dirname(os.path.abspath(path))), now)
    except Exception:                      # never lose the push status for this
        pass
    _write(path, status)
    return status


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ["--refused"] and len(argv) == 2:
        with open(argv[1], errors="replace") as fh:
            return 0 if refused(fh.read()) else 1
    if argv[:1] == ["--tidy"] and len(argv) == 3:
        record_tidy(argv[1], argv[2])
        return 0
    if len(argv) not in (2, 3):
        print(__doc__.splitlines()[2].strip(), file=sys.stderr)
        return 2
    text = ""
    if len(argv) == 3:
        try:
            with open(argv[2], errors="replace") as fh:
                text = fh.read()
        except OSError:
            pass
    record(argv[0], argv[1], text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
