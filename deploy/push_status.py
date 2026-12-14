"""The server push's status, for the daily comparison's health table (deploy/push_results.sh).

    python3 deploy/push_status.py STATUS_FILE RESULT [GIT_ERROR_FILE]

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

push_results.sh then publishes the file alone on the branch "server-push-status" (a commit on
top of the main already on GitHub), which a refused data push cannot stop; the scheduled run
copies it into data/health.json ("server_push") and the health table shows it. Standard
library only; it never prints or keeps anything but the status.
"""

import json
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


def record(path, result, error_text="", now=None):
    if result not in RESULTS:
        raise ValueError(f"result must be one of {', '.join(RESULTS)}")
    now = (now or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ")
    try:
        with open(path) as fh:
            status = json.load(fh)
        if not isinstance(status, dict):
            status = {}
    except (OSError, ValueError):
        status = {}
    status.update(updated=now, result=result)
    if result in ("pushed", "nothing new"):
        status.update(last_ok=now, blocked_since=None, reason=None)
    else:
        status["blocked_since"] = status.get("blocked_since") or now
        status["reason"] = scrub(error_text)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path + ".tmp", "w") as fh:
        json.dump(status, fh, indent=1, sort_keys=True)
    os.replace(path + ".tmp", path)
    return status


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ["--refused"] and len(argv) == 2:
        with open(argv[1], errors="replace") as fh:
            return 0 if refused(fh.read()) else 1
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
