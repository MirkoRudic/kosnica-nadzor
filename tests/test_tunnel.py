"""L2 (QA 05.12): every start() leaves exactly one watch thread, and no cloudflared runs after stop().

cloudflared is a fake shell script (sleeps); the real one is never started.
"""
import os
import threading
import time
import unittest

from kn import tunnel
from tests.helpers import fresh_data


def watchers():
    return [t for t in threading.enumerate() if t.name == "tunnel-watch" and t.is_alive()]


@unittest.skipIf(os.name == "nt", "fake cloudflared is a shell script")
class TunnelTest(unittest.TestCase):
    def test_one_watch_and_no_orphans(self):
        d = fresh_data()
        exe = d / "cloudflared"
        exe.write_text("#!/bin/sh\nexec sleep 1726\n")
        exe.chmod(0o755)
        t = tunnel.Tunnel(exe, d / "cf.txt", 9128)
        t.POLL, t.RESTART_WAIT = 0.1, 0.1
        procs = []
        orig = t._spawn
        def spawn():
            orig()
            procs.append(t.proc)
        t._spawn = spawn
        t.start("")
        t.start("tok")
        t.stop(); t.start("")
        time.sleep(0.5)
        self.assertEqual(len(watchers()), 1)
        t.proc.kill()
        time.sleep(1.5)
        alive = [p for p in procs if p.poll() is None]
        self.assertEqual(len(alive), 1)
        t.stop()
        time.sleep(0.5)
        self.assertEqual([p for p in procs if p.poll() is None], [])
        self.assertEqual(watchers(), [])


if __name__ == "__main__":
    unittest.main()
