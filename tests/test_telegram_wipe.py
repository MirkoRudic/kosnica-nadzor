"""/ocistichat: every message the bot saw or sent in the group in the last 48 h is deleted (after confirmation)."""
import time
import unittest

from tests.helpers import fresh_data
from kn import telegram


class WipeTest(unittest.TestCase):
    def setUp(self):
        self.d = fresh_data()
        self.calls = []
        b = telegram.Bot("", lambda: -100, lambda *a: None, lambda c: self.cmds.append(c), lambda *a: "ok")
        b.seen_file = self.d / "tg_sve.json"
        mid = iter(range(500, 600))
        def call(method, data=None, files=None, timeout=20):
            self.calls.append((method, data))
            return {"message_id": next(mid)} if method.startswith("send") else True
        b._call = call
        b.token = "x"
        self.cmds = []
        self.b = b

    def msg(self, mid, text="hej", chat=-100):
        return {"message": {"message_id": mid, "text": text, "chat": {"id": chat, "type": "supergroup"}}}

    def test_remembers_sent_and_received_in_group_only(self):
        self.b.send("uzbuna")
        self.b._handle(self.msg(10, "ljudi pišu"))
        self.b._handle(self.msg(11, "/ocistichat"))
        self.b._handle(self.msg(99, "drugi čet", chat=-555))
        self.assertEqual(sorted(self.b.seen_ids()), [10, 11, 500])
        self.assertEqual(self.cmds, ["ocistichat"])

    def test_wipe_deletes_all_and_forgets(self):
        self.b.send("a"); self.b._handle(self.msg(10)); self.b.send("b")
        n, total = self.b.wipe()
        deleted = sorted(d["message_id"] for m, d in self.calls if m == "deleteMessage")
        self.assertEqual(deleted, [10, 500, 501])
        self.assertEqual((n, total), (3, 3))
        self.assertEqual(self.b.seen_ids(), [])

    def test_older_than_48h_dropped(self):
        self.b._remember(7, time.time() - 49 * 3600)
        self.b._remember(8)
        self.assertEqual(self.b.seen_ids(), [8])


if __name__ == "__main__":
    unittest.main()
