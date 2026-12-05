"""L1 (QA 05.12): an alert is not lost after the first failed send (429, 5xx, parse error).

Fake Telegram is a small HTTP server on 127.0.0.1 (KN_TEST_PORT, default 9128); the real Telegram is never used.
"""
import json
import os
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from kn import telegram

PORT = int(os.environ.get("KN_TEST_PORT", "9128"))


class FakeTg(BaseHTTPRequestHandler):
    replies = []   # list of (status, body) for the next calls; empty = ok
    calls = []
    down = False   # K2: every call answers 502 (Telegram not reachable)

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"{}")
        FakeTg.calls.append(body)
        if FakeTg.down:
            st, d = 502, b"Bad Gateway"
        elif FakeTg.replies:
            st, d = FakeTg.replies.pop(0)
        elif self.path.endswith("/getUpdates"):
            time.sleep(0.2)
            st, d = 200, {"ok": True, "result": []}
        else:
            st, d = 200, {"ok": True, "result": {"message_id": 55, "username": "kosnica_test_bot"}}
        raw = json.dumps(d).encode() if isinstance(d, dict) else d
        self.send_response(st)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def log_message(self, *a):
        pass


class SendRetryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = ThreadingHTTPServer(("127.0.0.1", PORT), FakeTg)
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.api = telegram.API
        telegram.API = f"http://127.0.0.1:{PORT}/bot{{}}/{{}}"

    @classmethod
    def tearDownClass(cls):
        telegram.API = cls.api
        cls.srv.shutdown()
        cls.srv.server_close()

    def setUp(self):
        FakeTg.replies, FakeTg.calls, FakeTg.down = [], [], False
        b = telegram.Bot.__new__(telegram.Bot)   # no polling thread
        b.token, b.get_chat, b.seen_file = "T", (lambda: -100111), None
        b._seen_lock = threading.Lock()
        b.RETRY_WAIT = (0.05, 0.05, 0.05)
        self.bot = b

    def test_429_waits_and_sends_again(self):
        FakeTg.replies = [(429, {"ok": False, "error_code": 429, "description": "Too Many Requests: retry after 1",
                                 "parameters": {"retry_after": 1}})]
        self.assertEqual(self.bot.send("<b>K1</b>: greška"), 55)
        self.assertEqual(len(FakeTg.calls), 2)

    def test_5xx_sends_again(self):
        FakeTg.replies = [(502, b"Bad Gateway"), (500, {"ok": False, "error_code": 500, "description": "Internal"})]
        self.assertEqual(self.bot.send("pauza"), 55)
        self.assertEqual(len(FakeTg.calls), 3)

    def test_parse_error_sends_plain_text(self):
        FakeTg.replies = [(400, {"ok": False, "error_code": 400,
                                 "description": "Bad Request: can't parse entities: unsupported start tag"})]
        self.assertEqual(self.bot.send("<b>K1</b>: posao <a&b>"), 55)
        self.assertEqual(len(FakeTg.calls), 2)
        self.assertNotIn("parse_mode", FakeTg.calls[1])
        self.assertEqual(FakeTg.calls[1]["text"], "K1: posao <a&b>")

    def test_other_400_not_repeated(self):
        FakeTg.replies = [(400, {"ok": False, "error_code": 400, "description": "Bad Request: chat not found"})]
        self.assertEqual(self.bot.send("x"), 0)
        self.assertEqual(len(FakeTg.calls), 1)

    def test_job_name_escaped(self):
        from tests import fakecore
        c, p = fakecore.make()
        p.status.update({"printFileName": "/usr/data/<a&b>.gcode"})
        self.assertIn("&lt;a&amp;b&gt;", c._job_line(p))

    # K2 (QA 05.12): when Telegram does not answer, the header must not stay green ("Telegram: Radionica")
    def _wait(self, cond, s):
        t = time.time() + s
        while time.time() < t and not cond():
            time.sleep(0.05)
        return cond()

    def test_failed_send_clears_state_until_next_success(self):
        self.bot.ok, self.bot.send_ok = True, True
        FakeTg.down = True
        self.assertEqual(self.bot.send("pauza"), 0)
        self.assertFalse(self.bot.connected())
        FakeTg.down = False
        self.assertEqual(self.bot.send("pauza"), 55)
        self.assertTrue(self.bot.connected())

    def test_poll_error_clears_state_and_reconnects(self):
        b = telegram.Bot("T", lambda: -100111, lambda *a: None, lambda *a: None, lambda *a: None)
        try:
            self.assertTrue(self._wait(b.connected, 3), "bot did not connect to the fake Telegram")
            FakeTg.down = True
            self.assertTrue(self._wait(lambda: not b.connected(), 3), "Telegram down, state still ok")
            FakeTg.down = False
            self.assertTrue(self._wait(b.connected, 10), "Telegram back, state not ok again")
        finally:
            b.stop()
            FakeTg.down = False
            time.sleep(0.5)


if __name__ == "__main__":
    unittest.main()
