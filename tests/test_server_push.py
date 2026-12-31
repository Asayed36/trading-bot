"""Checks for the server push's status (deploy/push_status.py), its row in the daily comparison's
health table and in data/health.json (screener/health.py, run.py), and the secret scanning
exclusion for recorded data (.github/secret_scanning.yml). The script itself, with a refused
push, is tested in tests/test_launch_ops.py. Run with:  python -m unittest -v
"""

import base64
import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "deploy"))

import push_status as ps  # noqa: E402
from run import load_config  # noqa: E402
from screener import health  # noqa: E402
from screener.github_issues import GitHubIssues  # noqa: E402

CFG = load_config()
NOW = datetime(2026, 12, 14, 12, 0, tzinfo=timezone.utc)
# a pump.fun address that looks like a key, built at run time (never written in this file)
LOOKALIKE = "AKA" + "P" + "bH1kQ7wXyZ3mN8vR2tL5pK9sD4fG6hJ" + "pump"
REFUSAL = f"""remote: error: GH013: Repository rule violations found for refs/heads/main.
remote:
remote: - GITHUB PUSH PROTECTION
remote:   —————————————————————————————————————————
remote:     Resolve the following violations before pushing again
remote:
remote:     - Push cannot contain secrets
remote:
remote:      —— VolcEngine Access Key ID ——————————————————————————
remote:        locations:
remote:          - commit: 3f9c2a1b7e8d4c6a0b5f9e2d1c3a7b8e9f0a1b2c
remote:            path: data/viral/launches-2026-12-12.csv:4187
remote:
remote:        (?) To push, remove secret from commit(s) or follow this URL to allow the secret.
remote:        https://github.com/o/r/security/secret-scanning/unblock-secret/2qAbCdEfGhIjKlMnOp
remote:
To https://github.com/o/r.git
 ! [remote rejected] HEAD -> main (push declined due to repository rule violations)
error: failed to push some refs to 'https://github.com/o/r.git'
{LOOKALIKE}
"""


class ScrubTests(unittest.TestCase):
    def test_the_reason_keeps_what_matters_and_nothing_secret_like(self):
        reason = ps.scrub(REFUSAL)
        for kept in ("GH013: Repository rule violations found for refs/heads/main",
                     "GITHUB PUSH PROTECTION", "Push cannot contain secrets",
                     "secret type: VolcEngine Access Key ID",
                     "path: data/viral/launches-2026-12-12.csv:4187",
                     "push declined due to repository rule violations"):
            self.assertIn(kept, reason)
        for gone in (LOOKALIKE, "3f9c2a1b7e8d4c6a0b5f9e2d1c3a7b8e9f0a1b2c", "unblock-secret",
                     "2qAbCdEfGhIjKlMnOp", "https://", "(?)", "secret type: —"):
            self.assertNotIn(gone, reason)
        self.assertLessEqual(len(reason), 400)
        self.assertEqual(ps.scrub(""), "no reason given by git")

    def test_a_rule_refusal_is_told_from_other_failures(self):
        self.assertTrue(ps.refused(REFUSAL))
        for other in ("fatal: unable to access 'https://github.com/o/r.git/': Could not resolve host",
                      " ! [rejected]        HEAD -> main (fetch first)", ""):
            self.assertFalse(ps.refused(other), other)


class RecordTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = os.path.join(self.tmp.name, "data", "server-push-status.json")

    def test_blocked_since_the_first_refusal_until_a_good_push(self):
        ps.record(self.path, "pushed", now=NOW - timedelta(days=3))
        s = ps.record(self.path, "blocked", REFUSAL, now=NOW - timedelta(days=2))
        self.assertEqual((s["result"], s["blocked_since"], s["last_ok"]),
                         ("blocked", "2026-12-12T12:00:00Z", "2026-12-11T12:00:00Z"))
        s = ps.record(self.path, "failed", "fatal: unable to access: Could not resolve host",
                      now=NOW - timedelta(days=1))
        self.assertEqual(s["blocked_since"], "2026-12-12T12:00:00Z")      # still the first
        self.assertIn("Could not resolve host", s["reason"])
        s = ps.record(self.path, "pushed", now=NOW)
        self.assertEqual((s["blocked_since"], s["reason"], s["last_ok"]),
                         (None, None, "2026-12-14T12:00:00Z"))
        s = ps.record(self.path, "nothing new", now=NOW + timedelta(hours=1))
        self.assertEqual((s["result"], s["blocked_since"]), ("nothing new", None))
        with open(self.path) as fh:
            self.assertNotIn(LOOKALIKE, fh.read())

    def test_the_command_line(self):
        err = os.path.join(self.tmp.name, "err")
        with open(err, "w") as fh:
            fh.write(REFUSAL)
        script = os.path.join(HERE, "deploy", "push_status.py")
        run = subprocess.run([sys.executable, script, self.path, "blocked", err],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        with open(self.path) as fh:
            self.assertEqual(json.load(fh)["result"], "blocked")
        self.assertEqual(subprocess.run([sys.executable, script, "--refused", err]).returncode, 0)
        with open(err, "w") as fh:
            fh.write("fatal: unable to access\n")
        self.assertEqual(subprocess.run([sys.executable, script, "--refused", err]).returncode, 1)
        bad = subprocess.run([sys.executable, script, self.path, "maybe"], capture_output=True)
        self.assertNotEqual(bad.returncode, 0)


    def test_the_disk_is_measured_with_every_push_and_the_tidy_up_kept(self):
        git = os.path.join(self.tmp.name, ".git", "objects")
        os.makedirs(git)
        with open(os.path.join(git, "x"), "wb") as fh:
            fh.write(os.urandom(300_000))
        s = ps.record_tidy(self.path, "started", now=NOW - timedelta(days=1))
        self.assertEqual(s["tidy"]["failing_since"], "2026-12-13T12:00:00Z")
        s = ps.record(self.path, "pushed", now=NOW)
        d = s["disk"]
        self.assertGreaterEqual(d["git_bytes"], 300_000)
        self.assertLess(d["git_bytes"], 400_000)
        self.assertTrue(0 < d["used_pct"] <= 100 and 0 < d["free_bytes"] < d["total_bytes"])
        self.assertEqual(d["measured_at"], "2026-12-14T12:00:00Z")
        self.assertEqual(s["tidy"]["result"], "started")            # a push keeps it
        ps.record_tidy(self.path, "failed: git exit code 1", now=NOW)
        with open(self.path) as fh:
            tidy = json.load(fh)["tidy"]
        self.assertEqual(tidy["failing_since"], "2026-12-13T12:00:00Z")    # still the first
        tidy = ps.record_tidy(self.path, "ok", now=NOW)["tidy"]
        self.assertEqual((tidy["failing_since"], tidy["last_ok"]), (None, "2026-12-14T12:00:00Z"))

    def test_a_disk_that_cannot_be_measured_never_loses_the_push_status(self):
        with mock.patch.object(ps, "disk", side_effect=OSError("no")):
            self.assertEqual(ps.record(self.path, "pushed", now=NOW)["result"], "pushed")

    def test_used_percent_is_what_df_shows(self):
        # 100 blocks, 20 free of which 5 only for root: 80 used, 15 usable -> 84.2 -> 85%
        v = os.statvfs_result((4096, 4096, 100, 20, 15, 0, 0, 0, 0, 255))
        with mock.patch.object(ps.os, "statvfs", lambda root: v):
            self.assertEqual(ps.disk(self.tmp.name, "t")["used_pct"], 85)


class HealthTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.d = self.tmp.name
        self.rows = []

    def add(self, name, status, detail, problem=None):
        self.rows.append((name, status, detail, problem))

    def status(self, **kw):
        s = {"updated": "2026-12-14T11:02:00Z", "result": "pushed",
             "last_ok": "2026-12-14T11:02:00Z", "blocked_since": None, "reason": None}
        s.update(kw)
        health.record_server_push(self.d, s, NOW)

    def test_nothing_published_yet(self):
        health.record_server_push(self.d, None, NOW)            # no branch yet: nothing kept
        health.add_server_push(self.add, self.d, CFG, NOW)
        ((name, status, detail, _),) = self.rows
        self.assertEqual((name, status), ("server push", health.INFO))
        self.assertIn("no status from the server yet", detail)

    def test_working(self):
        self.status()
        health.add_server_push(self.add, self.d, CFG, NOW)
        ((_, status, detail, problem),) = self.rows
        self.assertEqual((status, problem), (health.OK, None))
        self.assertIn("last attempt 2026-12-14 11:02 UTC (58 min ago): pushed", detail)

    def test_blocked_shows_since_when_and_why(self):
        self.status(result="blocked", blocked_since="2026-12-12T03:02:00Z",
                    last_ok="2026-12-12T02:02:00Z", reason=ps.scrub(REFUSAL))
        health.add_server_push(self.add, self.d, CFG, NOW)
        ((_, status, detail, problem),) = self.rows
        self.assertEqual(status, health.WARN)
        self.assertTrue(detail.startswith("server push blocked since 2026-12-12 03:02 UTC"), detail)
        self.assertIn("VolcEngine Access Key ID", detail)
        self.assertIn("last good push 2026-12-12 02:02 UTC", detail)
        self.assertTrue(problem.startswith("server push blocked since 2026-12-12 03:02 UTC: "),
                        problem)

    def test_silence_warns(self):
        self.status(updated="2026-12-14T07:00:00Z", last_ok="2026-12-14T07:00:00Z")
        health.add_server_push(self.add, self.d, CFG, NOW)
        ((_, status, detail, _),) = self.rows
        self.assertEqual(status, health.WARN)
        self.assertIn("no status from the server since 2026-12-14 07:00 UTC", detail)

    GB = 1024 ** 3

    def disk_row(self, used, tidy=None):
        self.rows.clear()
        self.status(disk={"total_bytes": 25 * self.GB, "free_bytes": 3.5 * self.GB,
                          "used_pct": used, "git_bytes": 10.58 * self.GB,
                          "measured_at": "2026-12-14T11:02:00Z"}, tidy=tidy)
        health.add_server_disk(self.add, self.d, CFG, NOW)
        ((name, status, detail, problem),) = self.rows
        self.assertEqual(name, "server disk")
        return status, detail, problem

    def test_disk_warns_at_80_and_is_urgent_at_90(self):
        ok = {"last_ok": "2026-12-14T03:00:00Z", "failing_since": None, "result": "ok"}
        status, detail, problem = self.disk_row(79, ok)
        self.assertEqual((status, problem), (health.OK, None))
        self.assertIn("79% used, 3.5 GB free of 25.0 GB; .git 10.6 GB; measured 2026-12-14 11:02 "
                      "UTC", detail)
        self.assertIn(".git last tidied 2026-12-14 03:00 UTC", detail)
        for used in (80, 89):
            status, detail, problem = self.disk_row(used, ok)
            self.assertEqual(status, health.WARN)
            self.assertNotIn("URGENT", detail + problem)
        for used in (90, 100):
            status, detail, problem = self.disk_row(used, ok)
            self.assertEqual(status, health.WARN)
            self.assertTrue(detail.startswith("URGENT: ") and problem.startswith("URGENT: "))

    def test_a_tidy_up_that_stopped_working_warns_after_three_days(self):
        failing = {"result": "failed: git exit code 128", "failing_since": "2026-12-13T03:00:00Z"}
        self.assertEqual(self.disk_row(40, failing)[0], health.OK)
        status, detail, problem = self.disk_row(40, dict(failing,
                                                         failing_since="2026-12-10T03:00:00Z"))
        self.assertEqual(status, health.WARN)
        self.assertIn("has not worked since 2026-12-10 (failed: git exit code 128)", problem)

    def test_disk_not_measured_yet_or_unreadable(self):
        self.status()
        health.add_server_disk(self.add, self.d, CFG, NOW)
        self.assertEqual(self.rows[0][1], health.INFO)
        self.status(disk={"used_pct": 85})                         # incomplete: a row, no crash
        text = "\n".join(health.health_lines(self.d, CFG, NOW))
        self.assertIn("| server disk | ⚠️ unreadable status", text)

    def test_the_disk_reaches_health_json_and_the_table(self):
        self.disk_row(85)
        with open(os.path.join(self.d, "health.json")) as fh:
            saved = json.load(fh)["server_push"]["disk"]
        self.assertEqual((saved["used_pct"], saved["free_bytes"]), (85, 3.5 * self.GB))
        text = "\n".join(health.health_lines(self.d, CFG, NOW))
        self.assertIn("| server disk | ⚠️ 85% used", text)
        self.assertIn("> - the server's disk is 85% full (3.5 GB free)", text)

    def test_the_repair_leaves_server_problems_to_you(self):
        from screener import repair
        for check in ("server push", "server disk"):
            self.assertEqual(repair.kind({"check": check, "detail": "x"})[0], "server")

    def test_in_the_health_table_and_kept_by_record_health(self):
        self.status(result="blocked", blocked_since="2026-12-12T03:02:00Z", reason="GH013")
        health.record_health(self.d, NOW, {"main": None})       # the run's own record keeps it
        with open(os.path.join(self.d, "health.json")) as fh:
            data = json.load(fh)
        self.assertEqual(data["server_push"]["blocked_since"], "2026-12-12T03:02:00Z")
        self.assertEqual(data["server_push"]["read_at"], NOW.isoformat())
        text = "\n".join(health.health_lines(self.d, CFG, NOW))
        self.assertIn("| server push | ⚠️ server push blocked since 2026-12-12 03:02 UTC", text)
        self.assertIn("> - server push blocked since 2026-12-12 03:02 UTC: GH013", text)


class GitHubReadTests(unittest.TestCase):
    def test_the_status_is_read_from_its_branch(self):
        status = {"result": "blocked", "blocked_since": "2026-12-12T03:02:00Z"}
        calls = []

        class Resp:
            status_code = 200

            def json(self):
                return {"content": base64.b64encode(json.dumps(status).encode()).decode()}

        def fake(method, url, **kw):
            calls.append((method, url))
            return Resp()
        gh = GitHubIssues("t", "o/r")
        with mock.patch("screener.github_issues.requests.request", fake):
            self.assertEqual(gh.file_json(health.SERVER_PUSH_FILE, health.SERVER_PUSH_BRANCH),
                             status)
        self.assertEqual(calls, [("GET", "https://api.github.com/repos/o/r/contents/"
                                         "data/server-push-status.json?ref=server-push-status")])

    def test_no_branch_yet_is_none(self):
        class Missing:
            status_code = 404

        with mock.patch("screener.github_issues.requests.request", lambda *a, **k: Missing()):
            self.assertIsNone(GitHubIssues("t", "o/r").file_json("x.json", "b"))

    def test_run_py_copies_it_and_never_stops_for_it(self):
        with open(os.path.join(HERE, "run.py")) as fh:
            source = fh.read()
        self.assertIn("record_server_push(folder, issues.file_json(SERVER_PUSH_FILE, "
                      "SERVER_PUSH_BRANCH)", source)
        block = source[source.index("record_server_push(folder"):]
        self.assertIn("except Exception", block[:400])


class SecretScanningTests(unittest.TestCase):
    """.github/secret_scanning.yml: recorded data only (docs.github.com's documented format)."""

    def test_only_the_data_folder_is_excluded(self):
        with open(os.path.join(HERE, ".github", "secret_scanning.yml")) as fh:
            lines = [x.rstrip() for x in fh if x.strip() and not x.lstrip().startswith("#")]
        self.assertEqual(lines, ["paths-ignore:", '  - "data/**"'])

    def test_the_server_status_and_scripts_are_not_in_data_s_pushed_files(self):
        # the status file is never committed to main (it lives on its own branch)
        self.assertEqual(subprocess.run(["git", "check-ignore", "-q",
                                         "data/server-push-status.json"], cwd=HERE).returncode, 0)
        with open(os.path.join(HERE, "deploy", "push_results.sh")) as fh:
            script = fh.read()
        self.assertIn('STATUS=data/server-push-status.json', script)
        self.assertIn("STATUS_BRANCH=server-push-status", script)
        self.assertEqual(health.SERVER_PUSH_FILE, "data/server-push-status.json")
        self.assertEqual(health.SERVER_PUSH_BRANCH, "server-push-status")


if __name__ == "__main__":
    unittest.main()
