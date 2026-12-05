"""B1 (QA 05.12), UI in a real browser: through the tunnel the page has no "Odveži grupu", "Novi link" or
the tunnel switch; on the workshop PC it has them. Fake core, no printer, camera, Telegram or cloudflared."""
import unittest

from tests.helpers import fresh_data, start_server

try:
    from playwright.sync_api import sync_playwright
except ImportError:  # Playwright missing on this computer: UI test cannot run
    sync_playwright = None

IDS = ("#tgUnbind", "#cfNew", "#sRemote")


@unittest.skipIf(sync_playwright is None, "playwright not installed")
class RemoteUiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        fresh_data()
        from kn import settings
        s = settings.load(); s["remote_key"] = "K" * 32; settings.save(s)
        cls.srv, _, _ = start_server()
        cls.url = f"http://127.0.0.1:{cls.srv.server_address[1]}/"

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def visible(self, remote):
        with sync_playwright() as p:
            b = p.chromium.launch()
            ctx = b.new_context(extra_http_headers={"Cf-Ray": "x"} if remote else {})
            if remote:
                ctx.add_cookies([{"name": "kn_k", "value": "K" * 32, "url": self.url}])
            page = ctx.new_page()
            page.goto(self.url)
            page.click("#btnSettings")
            page.wait_for_selector("#settings:not([hidden])")
            page.wait_for_timeout(300)
            out = {}
            for area, ids in (("Telegram", IDS[:1]), ("Strana na telefonu", IDS[1:])):
                page.click(f".vsn-nav button:has-text('{area}')")
                out.update({i: page.evaluate("(s) => { const e = document.querySelector(s); const r = e.closest('label') || e;"
                                    " return !!(r.offsetWidth || r.offsetHeight); }", i) for i in ids})
            b.close()
            return out

    def test_hidden_through_tunnel(self):
        self.assertEqual(self.visible(True), {i: False for i in IDS})

    def test_shown_locally(self):
        out = self.visible(False)
        self.assertTrue(out["#tgUnbind"] and out["#cfNew"], out)

    def test_link_clicked_on_another_site_opens_page(self):
        """QA 05.12 krug 2 (localguard 1.2): the /?k= link clicked on another site (Telegram Web) opens the page
        in a real browser (cross-site top-level navigation; with 1.1 it was 403)."""
        import threading
        from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
        link = f"{self.url}?k={'K' * 32}"

        class Other(BaseHTTPRequestHandler):
            def do_GET(self):
                b = f'<a id="l" href="{link}">link</a>'.encode()
                self.send_response(200)
                self.send_header("Content-Type", "text/html")
                self.send_header("Content-Length", str(len(b)))
                self.end_headers()
                self.wfile.write(b)

            def log_message(self, *a):
                pass

        other = ThreadingHTTPServer(("127.0.0.1", 0), Other)  # localhost vs 127.0.0.1 = another site
        threading.Thread(target=other.serve_forever, daemon=True).start()
        try:
            with sync_playwright() as p:
                b = p.chromium.launch()
                page = b.new_context(extra_http_headers={"Cf-Ray": "x"}).new_page()
                page.goto(f"http://localhost:{other.server_address[1]}/")
                with page.expect_navigation():
                    page.click("#l")
                page.wait_for_selector("#btnSettings")
                self.assertEqual(page.url, self.url)
                b.close()
        finally:
            other.shutdown()


if __name__ == "__main__":
    unittest.main()
