"""Checks for running the launch bot on a server: the --test mode saves
nothing, and deploy/push_results.sh pushes the newest results even after an
older version left a rebase stuck (no git identity). Run with:
python -m unittest -v
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import launch_bot  # noqa: E402
from run import HERE  # noqa: E402
from tests import gitutil  # noqa: E402

SCRIPT = os.path.join(HERE, "deploy", "push_results.sh")


class TestModeTests(unittest.TestCase):
    def test_test_mode_uses_a_temporary_folder(self):
        seen = {}

        class FakeRunner:
            def __init__(self, cfg, folder):
                seen["folder"] = folder
                self.engine = mock.Mock(stats={"2026-10-01 22:00": {"launches_seen": 5}},
                                        traders={"90s": mock.Mock(state={"ever_bought": ["a"]})})
                self.kinds = {"create": 5, "reply": 2}

            async def main(self, stop_after=None):
                seen["stop_after"] = stop_after

        with mock.patch.object(launch_bot, "Runner", FakeRunner), \
                mock.patch("builtins.print") as printed:
            self.assertEqual(launch_bot.main(["--test"]), 0)
        self.assertEqual(seen["stop_after"], 120)               # long enough for 90s
        self.assertFalse(seen["folder"].startswith(os.path.join(HERE, "data")))
        self.assertFalse(os.path.exists(seen["folder"]))         # removed afterwards
        summary = printed.call_args.args[0]
        self.assertIn("nothing was saved to data/launch", summary)
        self.assertIn("launches_seen: 5", summary)
        self.assertIn("paper buys at 90s: 1", summary)
        self.assertIn("feed messages by type: create 5, reply 2", summary)


@unittest.skipUnless(shutil.which("git") and shutil.which("bash"), "needs git and bash")
class PushScriptTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = self.tmp.name
        # No global or system git config: like a fresh server without an identity.
        self.env = dict(os.environ, HOME=self.d, GIT_CONFIG_NOSYSTEM="1",
                        GIT_TERMINAL_PROMPT="0")
        for k in ("GIT_AUTHOR_NAME", "GIT_AUTHOR_EMAIL", "GIT_COMMITTER_NAME",
                  "GIT_COMMITTER_EMAIL"):
            self.env.pop(k, None)
        # (the checkouts are made without `git clone`, which sometimes failed on GitHub's
        # runners; a failing git command now shows git's own message: tests/gitutil.py)
        self.git("init", "-q", "--bare", "-b", "main", "origin.git")
        gitutil.init_checkout(self.path("origin.git"), self.path("dev"), self.env)
        dev = self.path("dev")
        os.makedirs(os.path.join(dev, "deploy"))
        os.makedirs(os.path.join(dev, "data", "launch"))
        shutil.copy(SCRIPT, os.path.join(dev, "deploy", "push_results.sh"))
        for name in ("push_status.py", "tidy_repo.sh"):
            shutil.copy(os.path.join(HERE, "deploy", name), os.path.join(dev, "deploy", name))
        self.write("dev/code.py", "v1\n")
        self.write("dev/old.py", "old\n")
        self.write("dev/data/launch/journal.csv", "row1\n")
        self.dev("add", "-A")
        self.dev("commit", "-qm", "init")
        self.dev("push", "-q", "origin", "main")
        gitutil.copy_checkout(self.path("dev"), self.path("server"), self.env)

    def tearDown(self):
        self.tmp.cleanup()

    def path(self, rel):
        return os.path.join(self.d, rel)

    def write(self, rel, text, mode="w"):
        with open(self.path(rel), mode) as fh:
            fh.write(text)

    def read(self, rel):
        with open(self.path(rel)) as fh:
            return fh.read()

    def git(self, *args, cwd=None, check=True):
        # a command that fails is run once more, and then says what git said
        return gitutil.run_git(args, cwd or self.d, self.env, check=check, retries=1)

    def dev(self, *args):
        return self.git("-c", "user.name=dev", "-c", "user.email=dev@x", *args,
                        cwd=self.path("dev"))

    def server(self, *args, check=True):
        return self.git(*args, cwd=self.path("server"), check=check)

    def push(self):
        return subprocess.run(["bash", "deploy/push_results.sh"], cwd=self.path("server"),
                              env=self.env, capture_output=True, text=True)

    def test_recovers_from_a_stuck_rebase_and_keeps_the_newest_results(self):
        # The old script: commit the results, then "git pull --rebase", which
        # stops half-way when git has no user.name/user.email.
        self.write("server/data/launch/journal.csv", "row2\n", "a")
        self.server("-c", "user.name=l", "-c", "user.email=l@x", "commit", "-qam", "results")
        self.write("dev/code.py", "v2\n")
        self.dev("rm", "-q", "old.py")
        self.dev("commit", "-qam", "code update")
        self.dev("push", "-q", "origin", "main")
        stuck = self.server("pull", "-q", "--rebase", "origin", "main", check=False)
        self.assertNotEqual(stuck.returncode, 0)
        self.assertTrue(os.path.isdir(self.path("server/.git/rebase-merge")))
        # The bot keeps writing; a local setting on the server is kept.
        self.write("server/data/launch/journal.csv", "row3\n", "a")
        self.write("server/local.txt", "mine\n")

        result = self.push()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Clearing an unfinished rebase.", result.stdout)
        self.assertIn("Pushed server results (data/launch).", result.stdout)
        self.dev("pull", "-q", "origin", "main")
        self.assertEqual(self.read("dev/data/launch/journal.csv"), "row1\nrow2\nrow3\n")
        self.assertEqual(self.read("server/code.py"), "v2\n")       # code updated like a pull
        self.assertFalse(os.path.exists(self.path("server/old.py")))
        self.assertEqual(self.read("server/local.txt"), "mine\n")
        self.assertFalse(os.path.isdir(self.path("server/.git/rebase-merge")))
        log = self.server("log", "--format=%an %s", "-3", "origin/main").stdout.splitlines()
        self.assertTrue(log[0].startswith("launch-bot Server paper results"))
        self.assertEqual(log[1], "dev code update")

        # Nothing new: nothing pushed.
        self.assertIn("No new server results.", self.push().stdout)

    # ---- the push status (deploy/push_status.py), published on its own branch ----

    # A pump.fun address that looks like a VolcEngine key, built at run time so this file never
    # contains one (push protection would refuse this repository's own push).
    LOOKALIKE = "AKA" + "P" + "bH1k" + "Q7wXyZ3mN8vR2tL5pK9sD4fG6hJ" + "pump"

    def refuse_lookalikes(self):
        """origin.git answers like GitHub's push protection for a push to main that adds the
        look-alike address; other pushes (the status branch) go through."""
        hook = self.path("origin.git/hooks/pre-receive")
        self.write("origin.git/hooks/pre-receive", f"""#!/bin/sh
while read old new ref; do
  [ "$ref" = "refs/heads/main" ] || continue
  if git diff "$old" "$new" | grep -q "{self.LOOKALIKE}"; then
    echo "error: GH013: Repository rule violations found for refs/heads/main."
    echo "- GITHUB PUSH PROTECTION"
    echo "  —— VolcEngine Access Key ID ——————————————————————"
    echo "    locations:"
    echo "      - commit: $new"
    echo "        path: data/launch/journal.csv:2"
    echo "    (?) To push, remove secret from commit(s) or follow this URL to allow the secret."
    echo "    https://github.com/o/r/security/secret-scanning/unblock-secret/2qAbCdEfGhIjKlMnOpQrSt"
    echo "error: failed to push some refs"
    exit 1
  fi
done
exit 0
""")
        os.chmod(hook, 0o755)

    def published(self):
        """The status file as published on origin's server-push-status branch."""
        shown = self.git("--git-dir", self.path("origin.git"), "show",
                         "server-push-status:data/server-push-status.json")
        return json.loads(shown.stdout)

    def test_a_good_push_publishes_its_status_on_the_branch(self):
        self.write("server/data/launch/journal.csv", "row2\n", "a")
        result = self.push()
        self.assertEqual(result.returncode, 0, result.stderr)
        status = self.published()
        self.assertEqual((status["result"], status["blocked_since"], status["reason"]),
                         ("pushed", None, None))
        self.assertEqual(status["last_ok"], status["updated"])
        # the branch is main's tree plus the status file only
        main = self.git("--git-dir", self.path("origin.git"), "rev-parse", "main").stdout.strip()
        parent = self.git("--git-dir", self.path("origin.git"), "rev-parse",
                          "server-push-status^").stdout.strip()
        self.assertEqual(parent, main)
        changed = self.git("--git-dir", self.path("origin.git"), "diff", "--name-only", "main",
                           "server-push-status").stdout.split()
        self.assertEqual(changed, ["data/server-push-status.json"])
        # the status file never goes to main
        self.assertNotIn("server-push-status.json",
                         self.git("--git-dir", self.path("origin.git"), "ls-tree", "-r",
                                  "--name-only", "main").stdout)

    def test_a_refused_push_is_not_retried_and_its_reason_reaches_github(self):
        self.refuse_lookalikes()
        self.write("server/data/launch/journal.csv", f"{self.LOOKALIKE},launch\n", "a")
        main_before = self.git("--git-dir", self.path("origin.git"), "rev-parse", "main").stdout
        result = self.push()
        self.assertEqual(result.returncode, 1)
        self.assertIn("GitHub refused the server results", result.stderr)
        self.assertIn("not retried", result.stderr)
        self.assertNotIn("after 4 attempts", result.stderr)
        self.assertEqual(self.git("--git-dir", self.path("origin.git"), "rev-parse", "main").stdout,
                         main_before)                            # main unchanged...
        status = self.published()                                # ...the status still arrived
        self.assertEqual(status["result"], "blocked")
        self.assertEqual(status["blocked_since"], status["updated"])
        self.assertIn("GH013: Repository rule violations found", status["reason"])
        self.assertIn("VolcEngine Access Key ID", status["reason"])
        self.assertIn("path: data/launch/journal.csv:2", status["reason"])
        for leak in (self.LOOKALIKE, "unblock-secret", "2qAbCdEfGhIjKlMnOpQrSt"):
            self.assertNotIn(leak, json.dumps(status))
        first = status["blocked_since"]

        # Still refused an hour later: blocked since the FIRST refusal.
        with open(self.path("server/data/server-push-status.json")) as fh:
            saved = json.load(fh)
        saved["blocked_since"] = "2026-12-12T03:00:00Z"
        with open(self.path("server/data/server-push-status.json"), "w") as fh:
            json.dump(saved, fh)
        self.assertEqual(self.push().returncode, 1)
        self.assertEqual(self.published()["blocked_since"], "2026-12-12T03:00:00Z")
        self.assertNotEqual(first, None)

        # The exclusion takes effect (here: the hook is gone): the backlog goes through and
        # the status clears.
        os.remove(self.path("origin.git/hooks/pre-receive"))
        result = self.push()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.dev("pull", "-q", "origin", "main")
        self.assertIn(self.LOOKALIKE, self.read("dev/data/launch/journal.csv"))
        status = self.published()
        self.assertEqual((status["result"], status["blocked_since"], status["reason"]),
                         ("pushed", None, None))

    # ---- the daily tidy-up (deploy/tidy_repo.sh), after a good push ----

    def loose(self):
        return int(self.server("count-objects").stdout.split()[0])

    def objects(self):
        return set(self.server("cat-file", "--batch-all-objects",
                               "--batch-check=%(objectname)").stdout.split())

    def status(self):
        return json.loads(self.read("server/data/server-push-status.json"))

    def fake_git(self, repack):
        """A git in PATH that runs the shell line `repack` instead of "git ... repack"."""
        os.makedirs(self.path("bin"), exist_ok=True)
        self.write("bin/git", f"""#!/bin/sh
for a in "$@"; do [ "$a" = repack ] && {{ {repack}; }}; done
exec {shutil.which("git")} "$@"
""")
        os.chmod(self.path("bin/git"), 0o755)
        self.env["PATH"] = self.path("bin") + os.pathsep + os.environ["PATH"]

    def test_a_good_push_packs_the_repository_once_a_day_and_loses_nothing(self):
        # an object nothing points to (like the commit of a refused push) must stay too
        self.write("server/orphan", "only in git\n")
        orphan = self.server("hash-object", "-w", "orphan").stdout.strip()
        self.write("server/data/launch/journal.csv", "row2\n", "a")
        before = self.objects()
        result = self.push()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Tidied the repository", result.stdout)
        self.assertEqual(self.loose(), 0)
        self.assertLessEqual(before | {orphan}, self.objects())
        self.server("fsck", "--strict")
        self.assertEqual(self.read("server/data/launch/journal.csv"), "row1\nrow2\n")
        self.dev("pull", "-q", "origin", "main")
        self.assertEqual(self.read("dev/data/launch/journal.csv"), "row1\nrow2\n")
        self.assertEqual((self.status()["tidy"]["result"], self.status()["tidy"]["failing_since"]),
                         ("ok", None))

        # An hour later: pushed, not tidied again. Its status carries the tidy-up and the disk.
        self.write("server/data/launch/journal.csv", "row3\n", "a")
        result = self.push()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("Tidied", result.stdout)
        self.assertGreater(self.loose(), 0)
        published = self.published()
        self.assertEqual(published["tidy"]["result"], "ok")
        self.assertGreater(published["disk"]["git_bytes"], 0)

        # A day later: again.
        stamp = self.path("server/.git/server-tidy.stamp")
        os.utime(stamp, (os.path.getmtime(stamp) - 86400,) * 2)
        self.write("server/data/launch/journal.csv", "row4\n", "a")
        self.assertIn("Tidied", self.push().stdout)
        self.assertEqual(self.loose(), 0)

    def test_a_failing_or_hanging_tidy_up_never_fails_the_push(self):
        for repack, timeout, said in (("exit 7", "40m", "failed: git exit code 7"),
                                      ("exec sleep 60", "1s", "stopped: too slow")):
            with self.subTest(repack):
                self.fake_git(repack)
                self.env["TIDY_TIMEOUT"] = timeout
                stamp = self.path("server/.git/server-tidy.stamp")
                if os.path.exists(stamp):
                    os.remove(stamp)
                self.write("server/data/launch/journal.csv", said + "\n", "a")
                result = self.push()
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("WARNING: tidy-up", result.stderr)
                self.assertIn(said, self.git("--git-dir", self.path("origin.git"), "show",
                                             "main:data/launch/journal.csv").stdout)
                self.assertEqual(self.published()["result"], "pushed")
                tidy = self.status()["tidy"]
                self.assertIn(said, tidy["result"])
                self.assertIsNotNone(tidy["failing_since"])

    def test_without_the_tidy_script_the_push_still_works(self):
        os.remove(self.path("server/deploy/tidy_repo.sh"))
        self.write("server/data/launch/journal.csv", "row2\n", "a")
        self.assertEqual(self.push().returncode, 0)

    def test_no_tidy_up_after_a_refused_push_with_little_space_or_beside_a_gc(self):
        self.refuse_lookalikes()
        self.write("server/data/launch/journal.csv", f"{self.LOOKALIKE}\n", "a")
        self.assertEqual(self.push().returncode, 1)
        self.assertGreater(self.loose(), 0)
        os.remove(self.path("origin.git/hooks/pre-receive"))

        self.write("server/.git/gc.pid", f"{os.getpid()} here")     # a gc that is alive
        result = self.push()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("a git gc is already running", result.stdout)
        os.remove(self.path("server/.git/gc.pid"))

        self.env["TIDY_MIN_FREE_KB"] = str(10 ** 15)
        self.write("server/data/launch/journal.csv", "row3\n", "a")
        result = self.push()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.status()["tidy"]["result"], "skipped: too little free disk space")
        self.assertGreater(self.loose(), 0)
        # neither used up the day
        self.assertFalse(os.path.exists(self.path("server/.git/server-tidy.stamp")))

    def test_the_push_starts_no_background_gc(self):
        """git's own gc detaches and systemd kills it when the oneshot service's script ends."""
        self.server("config", "gc.auto", "1")
        # (origin.git plays GitHub here: its own gc is not the server's)
        self.git("--git-dir", self.path("origin.git"), "config", "receive.autogc", "false")
        self.env["GIT_TRACE"] = self.path("trace")
        self.write("server/data/launch/journal.csv", "row2\n", "a")
        self.assertEqual(self.push().returncode, 0)
        trace = self.read("trace")
        self.assertIn("built-in: git fetch", trace)
        self.assertNotIn("git gc", trace)
        self.assertNotIn("git maintenance", trace)

    def test_the_tidy_up_is_gentle_and_never_prunes(self):
        with open(os.path.join(HERE, "deploy", "tidy_repo.sh")) as fh:
            script = "\n".join(x for x in fh.read().splitlines() if not x.startswith("#"))
        for words in ("pack.threads=1", "pack.windowMemory=32m", "nice -n 19", "ionice -c3",
                      "timeout -k 60", "repack -d -q --geometric=2"):
            self.assertIn(words, script)
        for word in ("prune", "git gc", "reflog", "push -", "reset", "rm -rf", " data/launch"):
            self.assertNotIn(word, script.replace("a git gc is already", "").replace(
                "while a git gc started", ""))

    def test_clears_a_stuck_cherry_pick(self):
        self.write("server/data/launch/journal.csv", "row2\n", "a")
        self.server("-c", "user.name=l", "-c", "user.email=l@x", "commit", "-qam", "results")
        sha = self.server("rev-parse", "HEAD").stdout.strip()
        self.server("reset", "-q", "--hard", "origin/main")
        self.assertNotEqual(self.server("cherry-pick", sha, check=False).returncode, 0)
        self.assertTrue(os.path.exists(self.path("server/.git/CHERRY_PICK_HEAD")))
        result = self.push()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Clearing an unfinished cherry-pick.", result.stdout)
        self.dev("pull", "-q", "origin", "main")
        self.assertEqual(self.read("dev/data/launch/journal.csv"), "row1\nrow2\n")

    def test_pushes_main_1min_results_and_keeps_the_servers_copy(self):
        os.makedirs(self.path("server/data/main-1min"))
        self.write("server/data/main-1min/journal.csv", "buy1\n")
        self.write("server/data/main-1min/positions.json.tmp", "half-written")
        # GitHub's main moved on (the scheduled run committed main's files).
        self.write("dev/data/journal.csv", "main row\n")
        self.dev("add", "-A")
        self.dev("commit", "-qm", "Paper trading run")
        self.dev("push", "-q", "origin", "main")
        result = self.push()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Pushed server results (data/launch data/main-1min).", result.stdout)
        self.dev("pull", "-q", "origin", "main")
        self.assertEqual(self.read("dev/data/main-1min/journal.csv"), "buy1\n")
        self.assertFalse(os.path.exists(self.path("dev/data/main-1min/positions.json.tmp")))
        self.assertEqual(self.read("dev/data/journal.csv"), "main row\n")   # main's untouched
        # The bot keeps writing; the next push carries its newest rows.
        self.write("server/data/main-1min/journal.csv", "sell1\n", "a")
        self.assertEqual(self.push().returncode, 0)
        self.dev("pull", "-q", "origin", "main")
        self.assertEqual(self.read("dev/data/main-1min/journal.csv"), "buy1\nsell1\n")
        self.assertEqual(self.read("server/data/main-1min/journal.csv"), "buy1\nsell1\n")

    def test_a_folder_gitignore_blocks_is_skipped_and_the_others_still_pushed(self):
        # What happened on 2026-10-05: .gitignore didn't allow data/news-listings
        # yet, "git add" refused it and the whole push failed every hour.
        self.write("dev/.gitignore", "data/*\n!data/launch/\n")
        self.dev("add", "-A")
        self.dev("commit", "-qm", "ignore")
        self.dev("push", "-q", "origin", "main")
        self.server("pull", "-q", "origin", "main")
        os.makedirs(self.path("server/data/news-listings"))
        self.write("server/data/news-listings/journal.csv", "listing1\n")
        self.write("server/data/launch/journal.csv", "row2\n", "a")
        result = self.push()
        self.assertEqual(result.returncode, 3, result.stderr)
        self.assertIn("WARNING: could not add data/news-listings", result.stderr)
        self.assertIn("Pushed server results (data/launch).", result.stdout)
        self.dev("pull", "-q", "origin", "main")
        self.assertEqual(self.read("dev/data/launch/journal.csv"), "row1\nrow2\n")
        self.assertFalse(os.path.exists(self.path("dev/data/news-listings")))
        # Nothing new, but still a folder it can't add: still exit 3.
        self.assertEqual(self.push().returncode, 3)

        # The fixed .gitignore arrives on GitHub: the next run brings it in
        # before adding, so it heals by itself.
        self.write("dev/.gitignore", "data/*\n!data/launch/\n!data/news-listings/\n")
        self.dev("commit", "-qam", "fix ignore")
        self.dev("push", "-q", "origin", "main")
        result = self.push()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("WARNING", result.stderr)
        self.assertIn("Pushed server results (data/launch data/news-listings).", result.stdout)
        self.dev("pull", "-q", "origin", "main")
        self.assertEqual(self.read("dev/data/news-listings/journal.csv"), "listing1\n")


@unittest.skipUnless(shutil.which("git"), "needs git")
class GitignoreTests(unittest.TestCase):
    """The repository's .gitignore lets every server results file through
    (else the hourly push skips that folder), and still keeps out the
    half-written and private files."""

    def ignored(self, path):
        return subprocess.run(["git", "check-ignore", "-q", "--no-index", path], cwd=HERE,
                              capture_output=True).returncode == 0

    def test_server_results_are_allowed(self):
        for path in ("data/launch/90s/journal.csv", "data/main-1min/journal.csv",
                     "data/main-1min/a/journal.csv", "data/main-1min/b/positions.json",
                     "data/main-1min/b/entries.csv", "data/momentum/100pct-5min/journal.csv",
                     "data/news-listings/journal.csv", "data/news-listings/positions.json",
                     "data/news-listings/candidates.csv", "data/news-listings/ai_verdicts.csv",
                     "data/news-listings/health.json", "data/news/ai_verdicts.csv",
                     "data/news-listings/fast/journal.csv",
                     "data/news-listings/fast/positions.json",
                     "data/news-listings/fast/entries.csv"):
            self.assertFalse(self.ignored(path), path)

    def test_temporary_and_state_files_stay_out(self):
        for path in ("data/news-listings/positions.json.tmp", "data/news-listings/state.json",
                     "data/main-1min/a/positions.json.tmp",
                     "data/news-listings/fast/positions.json.tmp"):
            self.assertTrue(self.ignored(path), path)


if __name__ == "__main__":
    unittest.main()
