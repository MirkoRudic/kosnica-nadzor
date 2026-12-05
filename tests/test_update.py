"""L3 (QA 05.12): a failed pip install after pull is not reported as success and does not restart;
the code goes back to the commit before the pull. Also: names of locally changed files are whole.

git and pip are fakes (no network, no real repository changes).
"""
import os
import sys
import unittest
from unittest import mock

from kn import update
from tests.helpers import fresh_data


class FakeGit:
    def __init__(self, status=""):
        self.calls, self.head, self.status = [], "aaa1111", status

    def __call__(self, *args, timeout=120):
        self.calls.append(args)
        if args[0] == "rev-parse":
            return 0, self.head
        if args[0] == "pull":
            self.head = "bbb2222"
            return 0, "Fast-forward"
        if args[0] == "diff":
            return 0, "requirements.txt\nkn/core.py"
        if args[0] == "status":
            return 0, self.status.strip()  # git() strips its output
        if args[0] in ("fetch", "reset"):
            return 0, ""
        return 0, ""


@unittest.skipIf(os.name == "nt", "fake pip is a shell script")
class UpdateTest(unittest.TestCase):
    def setUp(self):
        d = fresh_data()
        update.init(d, version_file="version.py", launcher="x.pyw")
        (d / "requirements.txt").write_text("nepostojeci-paket==0.0.1\n")
        self.pip = d / "python"
        self.pip.write_text("#!/bin/sh\necho 'ERROR: No matching distribution'\nexit 1\n")
        self.pip.chmod(0o755)

    def test_pip_error_no_restart_and_reset(self):
        g = FakeGit()
        with mock.patch.object(update, "git", g), mock.patch.object(update.sys, "executable", str(self.pip)), \
                mock.patch.object(update, "restart") as rs, mock.patch("threading.Timer") as tm:
            r = update.apply("0.14.2")
        self.assertFalse(r["ok"])
        self.assertTrue(r.get("pip_error"))
        tm.assert_not_called()
        rs.assert_not_called()
        self.assertIn(("reset", "--keep", "aaa1111"), g.calls)

    def test_local_names_whole(self):
        g = FakeGit(" M kn/core.py\n M static/app.js\n")
        with mock.patch.object(update, "git", g):
            r = update.check()
        self.assertEqual(r["local"], ["kn/core.py", "static/app.js"])


if __name__ == "__main__":
    unittest.main()
