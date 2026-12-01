"""Fake printer and bot around the real kn/core.py (no printer, camera or Telegram)."""
import sys, time, tempfile, threading, json
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))
from pathlib import Path
from kn import settings, core as C
from kn.printer import Printer
from tests.helpers import fresh_data
D = fresh_data()
settings.init(D / "settings.json", C.DEFAULTS)
C.JOIN_S = 0.3  # the 8 s pause/error join, shortened for tests
SENT = []
class FakeP(Printer):
    def __init__(self, pid, on_change, cmd_ok=True):
        self.id, self.name, self.ip, self.port = pid, "K1 Max", "x", 1
        self.status, self.online, self.since_offline, self.last_msg = {}, True, time.time(), 0
        self.on_change = on_change; self.cmd_ok = cmd_ok; self.cmds = []
    def command(self, a): self.cmds.append(a); return self.cmd_ok
    def push(self, **d):
        old = dict(self.status); self.status.update(d); self.on_change(self, old, self.status)
class Bot:
    def edit_buttons(self, *a): pass
def make(cmd_ok=True):
    c = C.Core.__new__(C.Core)
    c.data = D; c.photos = D/"slike"; c.photos.mkdir(exist_ok=True); c.ign_dir = D/"np"; c.ign_dir.mkdir(exist_ok=True)
    from collections import deque
    c.events = deque(maxlen=300); c.ev_id = 0; c.bot = Bot(); c.tunnel=None; c.lock = threading.Lock()
    c.t0 = time.time(); c._scan_t = 0
    c.prev = {}; c.cams = {}; c.det = {}
    p = FakeP("k1", c._on_change, cmd_ok); c.printers = {"k1": p}
    c.track = {"k1": {"print_id": None, "move_t": time.time(), "move_key": None, "temp_bad_t": None,
               "warned": set(), "start_jpg": b"", "alarm_jpg": b"", "paused_by_app": False}}
    c._send_job_msg = lambda pid, text, photo=None, buttons=None: SENT.append(text.replace("\n"," | "))
    c.photo = lambda pid, box=None: b""
    class Prev:
        def set_job(self,*a): pass
        def set_objects(self,*a): pass
    c.prev["k1"] = Prev()
    class Det:
        def reset(self,*a): pass
    c.det["k1"] = Det()
    return c, p
def tg(): time.sleep(0.5); out = list(SENT); SENT.clear(); return out
