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
