"""VAJB install 1.0 - first install of a git copy (RULES.md P14). Based on Košnica Laser install.pyw 0.1.1.

Copy install.pyw and "Install App.vbs" into the app root (cp, not rewrite), rename the vbs to "Install <App>.vbs"
and set the four constants below. "Install <App>.vbs" finds or installs Python and starts this file.

Steps: .venv -> packages (requirements.txt) -> Desktop shortcut -> the app opens. Progress in a small window;
everything goes to data/logs/install.log. A second double click while setup runs only brings the window to the front.
The launcher keeps refreshing the shortcut at every start (P1); this one is only so that it exists after install.
"""
import ctypes
import os
import subprocess
import sys
import threading
import time
import tkinter as tk
from pathlib import Path
from tkinter import ttk

NAME = "Košnica Nadzor"                # app name: window title, shortcut name
LAUNCHER = "nadzor.pyw"                # .pyw (run with .venv pythonw) or .vbs (run with wscript)
ICON = "static/kosnica.ico"            # icon of the shortcut and of this window
ARGS = []                              # extra arguments for the first start (e.g. ["--instaliraj"])
BEFORE = [["taskkill", "/im", "go2rtc.exe", "/f"]]  # commands before pip, errors ignored (e.g. [["taskkill", "/im", "go2rtc.exe", "/f"]])

APP = Path(__file__).resolve().parent
LOGS = APP / "data" / "logs"
LOGS.mkdir(parents=True, exist_ok=True)
LOG = LOGS / "install.log"
LOCK = APP / "data" / "install.lock"
VENV = APP / ".venv"
PY = VENV / "Scripts" / "python.exe"
PYW = VENV / "Scripts" / "pythonw.exe"
NOWIN = 0x08000000
TITLE = f"{NAME} - instalacija"
BG, FG, MUTED, ACCENT, RED = "#121316", "#e8e9eb", "#9a9ea6", "#d9a441", "#e5484d"


def log(line):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')}  {line}\n")


def other_running() -> bool:
    """Another installer window is open: bring it to the front and stop (P5: no os.kill)."""
    if not LOCK.exists():
        return False
    try:
        pid = int(LOCK.read_text().strip())
        k = ctypes.windll.kernel32
        h = k.OpenProcess(0x1000, False, pid)
        if not h:
            return False
        code = ctypes.c_ulong()
        k.GetExitCodeProcess(h, ctypes.byref(code))
        k.CloseHandle(h)
        if code.value != 259:  # STILL_ACTIVE
            return False
        w = ctypes.windll.user32.FindWindowW(None, TITLE)
        if w:
            ctypes.windll.user32.ShowWindow(w, 9)
            ctypes.windll.user32.SetForegroundWindow(w)
        return True
    except (OSError, ValueError, AttributeError):
        return False  # stale or unreadable lock: install anyway


def run(cmd, status=None):
    log("$ " + " ".join(str(c) for c in cmd))
    p = subprocess.Popen([str(c) for c in cmd], cwd=APP, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         text=True, encoding="utf-8", errors="replace", creationflags=NOWIN)
    with open(LOG, "a", encoding="utf-8") as f:
        for line in p.stdout:
            f.write(line)
            t = line.strip()
            if status and t.startswith(("Collecting", "Downloading", "Installing collected")):
                status(t.replace("Collecting", "Preuzimam").replace("Downloading", "Preuzimam")
                       .replace("Installing collected packages:", "Instaliram:")[:70])
    return p.wait()


def desktop() -> Path:
    """Real Desktop folder (also when OneDrive moved it)."""
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                            r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders") as k:
            return Path(os.path.expandvars(winreg.QueryValueEx(k, "Desktop")[0]))
    except (OSError, ImportError):
        return Path.home() / "Desktop"


def target():
    """(program, arguments) that start the app without a console window."""
    if LAUNCHER.lower().endswith(".vbs"):
        return "wscript.exe", [str(APP / LAUNCHER)]
    return str(PYW), [str(APP / LAUNCHER)]


def shortcut():
    exe, args = target()
    q = lambda s: str(s).replace("'", "''")
    ps = (f"$s = (New-Object -ComObject WScript.Shell).CreateShortcut('{q(desktop() / (NAME + '.lnk'))}')\n"
          f"$s.TargetPath = '{q(exe)}'\n"
          f"$s.Arguments = '{q(' '.join(chr(34) + a + chr(34) for a in args))}'\n"
          f"$s.WorkingDirectory = '{q(APP)}'\n"
          f"$s.IconLocation = '{q(APP / ICON)}, 0'\n"
          f"$s.Description = '{q(NAME)}'\n$s.Save()\n")
    return run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", ps]) == 0


class Win:
    def __init__(self):
        self.r = tk.Tk()
        self.r.title(TITLE)
        self.r.configure(bg=BG)
        self.r.resizable(False, False)
        try:
            self.r.iconbitmap(str(APP / ICON))
        except tk.TclError:
            pass  # no icon is only cosmetic: setup goes on
        w, h = 460, 190
        self.r.geometry(f"{w}x{h}+{(self.r.winfo_screenwidth() - w) // 2}+{(self.r.winfo_screenheight() - h) // 2}")
        st = ttk.Style(self.r)
        st.theme_use("clam")
        st.configure("A.Horizontal.TProgressbar", troughcolor="#2a2d33", background=ACCENT, bordercolor=BG,
                     lightcolor=ACCENT, darkcolor=ACCENT)
        tk.Label(self.r, text=NAME, bg=BG, fg=FG, font=("Segoe UI Semibold", 15)).pack(pady=(26, 6))
        self.msg = tk.Label(self.r, text="Priprema…", bg=BG, fg=MUTED, font=("Segoe UI", 10), wraplength=400)
        self.msg.pack()
        self.bar = ttk.Progressbar(self.r, style="A.Horizontal.TProgressbar", length=400, maximum=100)
        self.bar.pack(pady=18)
        self.btns = tk.Frame(self.r, bg=BG)
        self.btns.pack()

    def status(self, text, pct=None, color=MUTED):
        def f():
            self.msg.configure(text=text, fg=color)
            if pct is not None:
                self.bar.stop()
                self.bar.configure(mode="determinate", value=pct)
        self.r.after(0, f)

    def busy(self):
        self.r.after(0, lambda: (self.bar.configure(mode="indeterminate"), self.bar.start(12)))

    def fail(self, text):
        def f():
            self.status(text, 0, RED)
            for label, fn in (("Otvori dnevnik", lambda: os.startfile(LOG)), ("Zatvori", self.r.destroy)):
                tk.Button(self.btns, text=label, command=fn, bg="#1a1c20", fg=FG, activebackground="#2a2d33",
                          activeforeground=FG, relief="flat", padx=14, pady=4, bd=0).pack(side="left", padx=6)
        self.r.after(0, f)


def work(w: Win):
    try:
        log(f"=== instalacija {NAME} ===")
        for cmd in BEFORE:
            run(cmd)
        if not PY.exists():
            w.status("Pravim Python okruženje…", 5)
            w.busy()
            base = Path(sys.executable).with_name("python.exe")
            if run([base if base.exists() else sys.executable, "-m", "venv", VENV], w.status):
                return w.fail("Python okruženje nije napravljeno.")
        w.status("Instaliram pakete (prvi put 1–3 minuta)…", 20)
        w.busy()
        run([PY, "-m", "pip", "install", "--disable-pip-version-check", "--upgrade", "pip", "-q"], w.status)
        if run([PY, "-m", "pip", "install", "--disable-pip-version-check", "-r", APP / "requirements.txt"], w.status):
            return w.fail("Paketi nisu instalirani. Pošalji dnevnik Claude-u.")
        w.status("Prečica na radnoj površini…", 95)
        if not shortcut():
            log("shortcut FAILED (the launcher tries again at start)")
        exe, args = target()
        subprocess.Popen([exe, *args, *ARGS], cwd=APP)
        log(f"started {LAUNCHER} {' '.join(ARGS)}")
        w.status(f"Gotovo. {NAME} se otvara.", 100, ACCENT)
        time.sleep(2.5)
        w.r.after(0, w.r.destroy)
    except Exception as e:  # any failure must reach the window and the log, not die silently in the thread
        log(f"ERROR {e!r}")
        w.fail("Instalacija nije uspela. Pošalji dnevnik Claude-u.")


def main():
    if other_running():
        return
    LOCK.write_text(str(os.getpid()))
    try:
        w = Win()
        threading.Thread(target=work, args=(w,), daemon=True).start()
        w.r.mainloop()
    finally:
        try:
            LOCK.unlink()
        except OSError:
            pass  # lock already gone: nothing to clean


if __name__ == "__main__":
    main()
