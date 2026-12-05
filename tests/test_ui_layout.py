"""UI in a real browser (QA 05.12, krug 2), fake core: no printer, camera, Telegram or cloudflared.
K1: the cards start right under the header (the free height goes below them, not into the empty #vvBars).
K2: the header shows when Telegram does not answer (state telegram.ok False), not the green group name."""
import unittest

from tests.helpers import FakeCore, fresh_data, start_server

try:
    from playwright.sync_api import sync_playwright
except ImportError:  # Playwright missing on this computer: UI test cannot run
    sync_playwright = None

TG = {"token": True, "ok": True, "name": "kosnica_test_bot", "chat": "Radionica", "link": ""}


def state(self):
    return {"printers": [], "events": [], "telegram": dict(TG)}


@unittest.skipIf(sync_playwright is None, "playwright not installed")
class LayoutUiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        fresh_data()
        FakeCore.state = state
        cls.srv, _, _ = start_server()
        cls.url = f"http://127.0.0.1:{cls.srv.server_address[1]}/"
        cls.pw = sync_playwright().start()
        cls.b = cls.pw.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        cls.b.close()
        cls.pw.stop()
        cls.srv.shutdown()
        del FakeCore.state

    def test_k1_no_gap_above_cards(self):
        for w, h in ((1280, 1000), (1280, 720), (390, 844)):
            page = self.b.new_page(viewport={"width": w, "height": h})
            page.goto(self.url)
            page.wait_for_timeout(300)
            r = page.evaluate("""() => { const b = (s) => document.querySelector(s).getBoundingClientRect();
                return {head: b('header').bottom, main: b('#main').top, foot: b('#foot').bottom, vh: innerHeight}; }""")
            page.close()
            self.assertLess(r["main"] - r["head"], 2, (w, h, r))   # #vvBars is empty: nothing between
            self.assertGreaterEqual(r["foot"], r["vh"] - 1, (w, h, r))  # footer stays at the bottom

    def test_k2_header_when_telegram_down(self):
        page = self.b.new_page(viewport={"width": 1280, "height": 800})
        try:
            TG["ok"] = False
            page.goto(self.url)
            page.wait_for_function("document.querySelector('#liveText').textContent !== 'Povezujem…'")
            self.assertEqual(page.get_attribute("#live", "class"), "live bad")
            self.assertEqual(page.text_content("#liveText"), "Telegram nije povezan")
        finally:
            TG["ok"] = True
            page.close()


if __name__ == "__main__":
    unittest.main()
