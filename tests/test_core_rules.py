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


if __name__ == "__main__":
    unittest.main()
