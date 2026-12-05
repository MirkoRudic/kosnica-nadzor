"""F9: the local server answers only its own window (DNS rebinding, CSRF), the tunnel only with the key."""
import unittest

from tests.helpers import fresh_data, request, start_server

EVIL = {"Origin": "https://evil.example", "Sec-Fetch-Site": "cross-site", "Content-Type": "text/plain"}


class GuardTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        fresh_data()
        cls.srv, cls.core, cls.calls = start_server()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def test_cross_site_post_refused(self):
        for path, body in (("/api/cmd", {"printer": "k1", "action": "stop"}), ("/api/shutdown", {}),
                           ("/api/settings", {"unbind_telegram": True}),
                           ("/api/secret", {"kind": "telegram", "token": "123456:" + "a" * 35})):
            code, _ = request(self.srv, "POST", path, body, EVIL)
            self.assertEqual(code, 403, path)
        self.assertEqual(self.core.commands, [])
        self.assertEqual(self.calls["shutdown"], 0)
        self.assertEqual(self.calls["secret"], [])

    def test_foreign_host_refused(self):
        code, _ = request(self.srv, "GET", "/api/settings", headers={"Host": "evil.example:8800"})
        self.assertEqual(code, 403)

    def test_own_page_allowed(self):
        port = self.srv.server_address[1]
        code, _ = request(self.srv, "POST", "/api/cmd", {"printer": "k1", "action": "pause"},
                          {"Origin": f"http://127.0.0.1:{port}", "Sec-Fetch-Site": "same-origin"})
        self.assertEqual(code, 200)
        self.assertEqual(request(self.srv, "GET", "/health")[0], 200)

    def test_tunnel_host_needs_key(self):
        cf = {"Host": "abc.trycloudflare.com", "Cf-Ray": "x", "Cf-Connecting-Ip": "1.2.3.4"}
        self.assertEqual(request(self.srv, "GET", "/api/settings", headers=cf)[0], 403)

    def test_tunnel_host_without_cf_headers_refused(self):
        code, _ = request(self.srv, "GET", "/api/settings", headers={"Host": "abc.trycloudflare.com"})
        self.assertEqual(code, 403)

    def test_tunnel_cross_site_post_refused_even_with_key(self):
        from kn import settings
        s = settings.load(); s["remote_key"] = "K" * 32; settings.save(s)
        cf = {"Host": "abc.trycloudflare.com", "Cf-Ray": "x", "Cookie": "kn_k=" + "K" * 32, **EVIL}
        self.assertEqual(request(self.srv, "POST", "/api/cmd", {"printer": "k1", "action": "stop"}, cf)[0], 403)
        ok = {"Host": "abc.trycloudflare.com", "Cf-Ray": "x", "Cookie": "kn_k=" + "K" * 32,
              "Origin": "https://abc.trycloudflare.com", "Sec-Fetch-Site": "same-origin"}
        self.assertEqual(request(self.srv, "POST", "/api/cmd", {"printer": "k1", "action": "pause"}, ok)[0], 200)

    def test_tunnel_cannot_unbind_relink_or_switch_off(self):
        """B1 (QA 05.12): the bound group, the link key and the tunnel itself are changed only on the workshop PC."""
        from kn import settings
        s = settings.load(); s["remote_key"] = "K" * 32; s["remote"] = True
        s["telegram"] = {"chat_id": -100111, "chat_name": "Radionica"}; settings.save(s)
        ok = {"Host": "abc.trycloudflare.com", "Cf-Ray": "x", "Cookie": "kn_k=" + "K" * 32,
              "Origin": "https://abc.trycloudflare.com", "Sec-Fetch-Site": "same-origin"}
        for body in ({"unbind_telegram": True}, {"new_link": True}, {"remote": False}):
            self.assertEqual(request(self.srv, "POST", "/api/settings", body, ok)[0], 403, body)
        s = settings.load()
        self.assertEqual(s["telegram"]["chat_id"], -100111)
        self.assertEqual(s["remote_key"], "K" * 32)
        self.assertTrue(s["remote"])
        self.assertEqual(request(self.srv, "POST", "/api/settings", {"theme": "light"}, ok)[0], 200)

    def test_tunnel_cannot_change_windows_start_or_tray(self):
        """B4 (QA 05.12): start with Windows and "stay by the clock" are the workshop PC's, like B1."""
        from kn import settings
        s = settings.load(); s["remote_key"] = "K" * 32; s["autostart"] = True; s["close_to_tray"] = True
        settings.save(s)
        ok = {"Host": "abc.trycloudflare.com", "Cf-Ray": "x", "Cookie": "kn_k=" + "K" * 32,
              "Origin": "https://abc.trycloudflare.com", "Sec-Fetch-Site": "same-origin"}
        for body in ({"autostart": False}, {"close_to_tray": False}):
            self.assertEqual(request(self.srv, "POST", "/api/settings", body, ok)[0], 403, body)
        s = settings.load()
        self.assertTrue(s["autostart"] and s["close_to_tray"])

    def test_link_from_another_site_opens_page(self):
        """QA 05.12 krug 2: the /?k= link clicked in Telegram Web (a top-level navigation from another site)
        opens the page; nothing else from another site gets in."""
        from kn import settings
        s = settings.load(); s["remote_key"] = "K" * 32; settings.save(s)
        nav = {"Host": "abc.trycloudflare.com", "Cf-Ray": "x", "Sec-Fetch-Site": "cross-site",
               "Sec-Fetch-Mode": "navigate", "Sec-Fetch-Dest": "document", "Sec-Fetch-User": "?1"}
        self.assertEqual(request(self.srv, "GET", "/?k=" + "K" * 32, headers=nav)[0], 303)
        key = {**nav, "Cookie": "kn_k=" + "K" * 32}
        self.assertEqual(request(self.srv, "GET", "/", headers=key)[0], 200)          # after the redirect
        self.assertEqual(request(self.srv, "GET", "/?k=wrong", headers=nav)[0], 403)  # wrong key: no page
        self.assertEqual(request(self.srv, "GET", "/api/settings", headers=key)[0], 403)
        self.assertEqual(request(self.srv, "GET", "/", headers={**key, "Sec-Fetch-Mode": "no-cors",
                                                                "Sec-Fetch-Dest": "image"})[0], 403)
        self.assertEqual(request(self.srv, "GET", "/", headers={**key, "Sec-Fetch-Dest": "iframe"})[0], 403)
        self.assertEqual(request(self.srv, "POST", "/api/cmd", {"printer": "k1", "action": "stop"},
                                 {**key, "Origin": "https://evil.example"})[0], 403)
        self.assertNotIn(("k1", "stop"), self.core.commands)
        local = {k: v for k, v in nav.items() if not k.startswith("Cf") and k != "Host"}
        self.assertEqual(request(self.srv, "GET", "/", headers=local)[0], 200)


if __name__ == "__main__":
    unittest.main()
