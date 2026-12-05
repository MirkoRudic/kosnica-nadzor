"""Rules in kn/core.py around a fake printer and bot (QA 2026-12-01)."""
import time
import unittest

from tests.fakecore import C, make, tg


class PauseByAppTest(unittest.TestCase):
    def setUp(self):
        self.wait = C.WAIT_S["pause"]
        C.WAIT_S["pause"] = 1

    def tearDown(self):
        C.WAIT_S["pause"] = self.wait

    def _runout_after(self, cmd_ok):
        c, p = make(cmd_ok=cmd_ok)
        p.push(state=1, printId="A", printFileName="/x/a.gcode")
        p.push(state=1, printId="A")
        tg()
        c.command("k1", "pause", "Mirko")
        time.sleep(1.6)
        tg()
        p.push(state=8, materialStatus=1)  # the printer pauses by itself: no filament
        return c, tg()

    def test_failed_pause_command_does_not_hide_printer_pause(self):
        c, sent = self._runout_after(cmd_ok=False)
        self.assertFalse(c.track["k1"]["paused_by_app"])
        self.assertTrue(sent, "printer pause after a failed app pause must reach Telegram")

    def test_unconfirmed_pause_does_not_hide_printer_pause(self):
        c, sent = self._runout_after(cmd_ok=True)
        self.assertFalse(c.track["k1"]["paused_by_app"])
        self.assertTrue(sent)



class OfflineDuringPauseTest(unittest.TestCase):
    def test_printer_lost_while_paused_is_reported(self):
        from kn import settings
        s = settings.load()
        for st in (1, 8):
            c, p = make()
            p.push(state=st, printId="A", printFileName="/x/a.gcode")
            tg()
            c.cams["k1"] = type("Cam", (), {"latest": lambda self: (None, 0)})()
            try:
                c._check("k1", p, s)
            except Exception:  # only the offline part matters here; the camera part needs a real camera
                pass
            p.online, p.since_offline = False, time.time() - 130
            c._check("k1", p, s)
            self.assertTrue(any("ne javlja" in m for m in tg()), f"state {st}")


class PauseErrorOneMessageTest(unittest.TestCase):
    """SPEC: pause and error at the same time or up to 8 s apart = one message, whichever comes first."""
    def _run(self, first_pause):
        import threading
        real = threading.Timer
        C.threading.Timer = lambda t, f, args=(): real(t / 8 if t == 8 else t, f, args)  # error wait 8 s -> 1 s
        try:
            c, p = make()
            p.push(state=1, printId="A", printFileName="/x/a.gcode")
            tg()
            if first_pause:
                p.push(state=8); time.sleep(0.2); p.push(err={"errcode": 101, "key": 72})
            else:
                p.push(err={"errcode": 101, "key": 72}); time.sleep(0.2); p.push(state=8)
            time.sleep(1.5)
            return tg()
        finally:
            C.threading.Timer = real

    def test_pause_then_error(self):
        sent = self._run(True)
        self.assertEqual(len(sent), 1, sent)
        self.assertIn("pauzirao", sent[0]); self.assertIn("101", sent[0])

    def test_error_then_pause(self):
        sent = self._run(False)
        self.assertEqual(len(sent), 1, sent)

    def test_pause_alone_still_told(self):
        c, p = make()
        p.push(state=1, printId="A", printFileName="/x/a.gcode"); tg()
        p.push(state=8); time.sleep(1.0)
        sent = tg()
        self.assertEqual(len(sent), 1, sent); self.assertIn("pauzirao", sent[0])

    def test_stop_from_screen_is_not_a_pause(self):
        c, p = make()
        p.push(state=1, printId="A", printFileName="/x/a.gcode"); tg()
        p.push(state=6); p.push(state=5); p.push(state=7); p.push(state=4); time.sleep(1.0)
        sent = tg()
        self.assertFalse(any("pauzirao" in m for m in sent), sent)


class CleanButtonTest(unittest.TestCase):
    """D1 (QA 05.12): "Obriši poruke" deletes the job's messages and its own message too (Mirko 25.11, AGENTS.md)."""
    def test_button_message_deleted_too(self):
        c, p = make()
        deleted = []
        c.bot.delete = lambda ids: deleted.extend(ids) or True
        c.bot.edit_buttons = lambda *a: None
        self.assertEqual(c.on_button("clean:k1:posao", "Mirko", msg_id=777), "Obrisano poruka: 1.")
        self.assertEqual(deleted, [777])

    def test_agents_md_matches(self):
        from tests.helpers import ROOT
        self.assertFalse("ta poruka ostaje" in (ROOT / "AGENTS.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
