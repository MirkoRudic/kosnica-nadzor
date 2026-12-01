"""Only a group gets bound by /start (AGENTS.md); a private chat never becomes the alert receiver."""
import unittest

from kn import telegram


class BindTest(unittest.TestCase):
    def make(self):
        self.bound, self.sent = [], []
        b = telegram.Bot("", lambda: (self.bound[-1] if self.bound else None),
                         lambda cid, name: self.bound.append(cid), lambda c: None, lambda *a: None)
        b.send = lambda text, **k: self.sent.append(text) or 1
        return b

    def upd(self, cid, typ):
        return {"message": {"text": "/start", "chat": {"id": cid, "type": typ, "first_name": "X", "title": "G"}}}

    def test_private_chat_not_bound(self):
        b = self.make()
        b._handle(self.upd(424242, "private"))
        self.assertEqual(self.bound, [])

    def test_group_bound(self):
        for typ in ("group", "supergroup"):
            b = self.make()
            b._handle(self.upd(-100111, typ))
            self.assertEqual(self.bound, [-100111], typ)


if __name__ == "__main__":
    unittest.main()
