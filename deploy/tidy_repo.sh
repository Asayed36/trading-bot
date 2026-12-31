#!/usr/bin/env bash
# Packs the server's git repository, at most once a day. Called by deploy/push_results.sh after
# a successful push; what happens here never changes that push's result.
#
# WHY: every hourly push stores a full copy of each changed data file as a "loose" object. Git
# normally packs them by itself: `git fetch` starts `git gc --auto`, which detaches into the
# background. launch-push is a oneshot service, and systemd kills whatever is left of a service
# when its script ends, so that gc was killed every hour and started from zero the next time
# (2026-12-31: 170,974 loose objects, 10.58 GiB, disk 85% full). So push_results.sh turns the
# automatic gc off, and this script does the work in the foreground.
#
# HOW: `git repack -d --geometric=2` puts all loose objects and small packs into one pack and
# leaves big packs alone. It only packs: it never deletes an object that isn't in a pack, never
# touches a branch, the history or a file in data/. (Measured on 2-3 days of real data: 287 MB
# became 16 MB, with 74 MB of memory.)
#
# Gentle on a 1 GB server: one thread, small windows, lowest CPU and disk priority, first in line
# if memory runs out (so never a bot), and stopped after TIDY_TIMEOUT (before the next push).
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1

STATUS=data/server-push-status.json
TIDY_TIMEOUT=${TIDY_TIMEOUT:-40m}
MIN_FREE_KB=${TIDY_MIN_FREE_KB:-1048576}      # packing needs some room: 1 GiB
gitdir=$(git rev-parse --git-dir) || exit 1
stamp="$gitdir/server-tidy.stamp"

note() { python3 deploy/push_status.py --tidy "$STATUS" "$1" || true; }

# At most once a day (23 h: the hourly timer is up to 5 minutes early or late).
if [ -n "$(find "$stamp" -mmin -1380 2>/dev/null)" ]; then exit 0; fi

# Only one at a time, and not while a git gc started by hand is running.
exec 9>"$gitdir/server-tidy.lock"
flock -n 9 || exit 0
pid=$(cut -d' ' -f1 "$gitdir/gc.pid" 2>/dev/null)     # "PID host", without a line end
if [ -n "$pid" ] && [ -d "/proc/$pid" ]; then
  echo "Tidy-up: a git gc is already running (process $pid); next time."
  exit 0
fi

free=$(df -Pk . | awk 'NR==2 {print $4}')
if [ "${free:-0}" -lt "$MIN_FREE_KB" ]; then
  echo "WARNING: tidy-up skipped, too little free disk space (${free:-?} kB)" >&2
  note "skipped: too little free disk space"
  exit 1
fi

touch "$stamp"
note started                                   # stays if this gets killed half-way
# Unfinished pack files that a killed git left behind (never finished data), over a day old.
find "$gitdir/objects/pack" -maxdepth 1 -type f \( -name 'tmp_*' -o -name '.tmp-*' \) \
  -mmin +1440 -delete 2>/dev/null

idle=""
if command -v ionice >/dev/null && ionice -c3 true 2>/dev/null; then idle="ionice -c3"; fi
(
  echo 1000 2>/dev/null >/proc/self/oom_score_adj || true
  # shellcheck disable=SC2086
  exec nice -n 19 $idle timeout -k 60 "$TIDY_TIMEOUT" git \
    -c pack.threads=1 -c pack.windowMemory=32m -c pack.deltaCacheSize=16m \
    -c core.packedGitWindowSize=16m -c core.packedGitLimit=64m \
    repack -d -q --geometric=2
)
code=$?
if [ "$code" -eq 0 ]; then
  echo "Tidied the repository: $(git count-objects -v | tr '\n' ' ')"
  note ok
elif [ "$code" -eq 124 ] || [ "$code" -eq 137 ]; then
  echo "WARNING: tidy-up stopped (over $TIDY_TIMEOUT, or out of memory)" >&2
  note "stopped: too slow or out of memory"
else
  echo "WARNING: tidy-up failed (git exit code $code)" >&2
  note "failed: git exit code $code"
fi
exit "$code"
