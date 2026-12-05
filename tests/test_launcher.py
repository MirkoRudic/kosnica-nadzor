"""Launcher nadzor.pyw (QA 05.12): PR1 - a second start lets the running app take focus before /api/show;
PR2 - restart after an update waits until the port is really free, not only until /health stops answering.
No real server of the app is started; the port is KN_TEST_PORT (default 9128)."""
import importlib.machinery
import importlib.util
import json
import os
import socket
import time
import unittest
from unittest import mock

from tests.helpers import ROOT

PORT = int(os.environ.get("KN_TEST_PORT", "9128"))


def load():
    os.environ["KN_PORT"] = str(PORT)
    loader = importlib.machinery.SourceFileLoader("nadzor_launcher", str(ROOT / "nadzor.pyw"))
    spec = importlib.util.spec_from_loader("nadzor_launcher", loader)
    m = importlib.util.module_from_spec(spec)
    loader.exec_module(m)
    return m


class Resp:
    def __init__(self, b): self.b = b
    def read(self): return self.b
    def __enter__(self): return self
    def __exit__(self, *a): pass


class LauncherTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.n = load()

    def test_show_running_allows_foreground_first(self):
        order = []
        def urlopen(req, timeout=0):
            url = req if isinstance(req, str) else req.full_url
            order.append(url.rsplit("/", 1)[-1])
            if url.endswith("health"):
                return Resp(json.dumps({"app": "kosnica-nadzor", "pid": 4321}).encode())
            return Resp(b'{"ok": true}')
        from kn import appwindow
        with mock.patch.object(self.n.urllib.request, "urlopen", urlopen), \
                mock.patch.object(appwindow, "allow_foreground", lambda pid: order.append(("allow", pid))):
            self.assertTrue(self.n.show_running())
        self.assertIn(("allow", 4321), order)
        self.assertLess(order.index(("allow", 4321)), order.index("show"))

    def test_restart_waits_for_free_port(self):
        s = socket.socket()
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind(("127.0.0.1", PORT)); s.listen(1)   # an old server that holds the port and does not answer HTTP
        try:
            self.n.PORT_WAIT = 0.6
            t = time.time()
            self.assertFalse(self.n.stop_running())
            self.assertGreater(time.time() - t, 0.5)
        finally:
            s.close()
        self.assertTrue(self.n.stop_running())


if __name__ == "__main__":
    unittest.main()
