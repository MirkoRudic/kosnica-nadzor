"""Shared test helpers: a fresh data/ folder and the web server with a fake core (no printer, camera or Telegram)."""
import http.client
import json
import os
import shutil
import tempfile
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def fresh_data():
    """Points the app at an empty data folder under the repo (F1) and returns it."""
    d = ROOT / "data" / "tmp" / "tests"
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    from kn import settings
    from kn.core import DEFAULTS
    settings.init(d / "settings.json", DEFAULTS)
    return d


class FakeCore:
    def __init__(self):
        self.printers, self.cams, self.prev, self.track, self.det = {}, {}, {}, {}, {}
        self.commands = []
        self.ign_dir = self.photos = Path(tempfile.gettempdir())
        self.bot = None

    def command(self, pid, action, who):
        self.commands.append((pid, action))
        return "ok"

    def state(self):
        return {"printers": []}


def start_server():
    from kn.web import make_server
    core = FakeCore()
    calls = {"shutdown": 0, "secret": []}
    srv = make_server(core, 0, lambda *a: calls.__setitem__("shutdown", calls["shutdown"] + 1),
                      lambda k, t: calls["secret"].append(k), lambda *a: None, {})
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, core, calls


def request(srv, method, path, body=None, headers=None):
    c = http.client.HTTPConnection("127.0.0.1", srv.server_address[1], timeout=5)
    h = {"Host": f"127.0.0.1:{srv.server_address[1]}", **(headers or {})}
    c.request(method, path, json.dumps(body) if body is not None else None, h)
    r = c.getresponse()
    return r.status, r.read()
