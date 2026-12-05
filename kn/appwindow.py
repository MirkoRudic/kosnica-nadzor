"""VAJB appwindow 1.4 - the app's own window (WebView2 through pywebview) instead of Edge --app (P3).

Why: Edge --app closes on X at once (no "Save changes?"), the launcher has to find its window by title,
and Edge options (mini menu, writing assistant) are undocumented. Our own window can stop X and ask,
hide to the tray, and has no Edge menus (default context menu and browser keys are off).

    import appwindow
    if appwindow.available():                     # pywebview + WebView2 runtime; else keep Edge --app
        appwindow.run(url, title, icon, DATA / "webview", hidden=False, closing=on_closing)   # main thread, blocks
    appwindow.show() / hide() / visible() / destroy() / js("code")    # from any thread
    appwindow.show(maximize=True)                 # double click on a file: in front and maximized
    appwindow.allow_foreground(pid)               # second start (launcher), before /api/show: lets the app take focus

closing() runs on the window's thread when X is pressed: return False to keep the window open.
It must not call show/hide/js itself (they wait for that same thread): start a thread for that.

1.2 (01.12.2026, Košnica Nadzor): the window and its taskbar button carry the app's .ico, not the Python icon
(own AppUserModelID per app, so it is also not grouped with other Python apps; WM_SETICON on the window).
1.3 (01.12.2026, Košnica Nadzor): destroy() of a hidden window could hang until called a second time (restart after
update waited 30 s and gave up): destroy is now tried up to 3 times and never blocks the caller for more than ~6 s.
If it still did not close (a window started hidden and never shown), destroy() returns False: the app finishes its
shutdown itself from that thread and leaves with hardexit.exit() (Košnica Nadzor nadzor.pyw `finish`).
1.4 (04.12.2026, PDFactory): show() brings the window in front (it opened behind other windows: Windows does not let
a background process take focus) and show(maximize=True) maximizes it. The second start, which Windows did let take
focus, passes that right on with allow_foreground(pid of the running app) before it calls /api/show.
"""
import ctypes
import re
import threading

try:
    import applog
except ImportError:                 # the app keeps its modules in a package (kn/, k3d/)
    from . import applog

log = applog.get("window")
_win = None
_visible = False
_shown_once = False
_ended = threading.Event()


def available() -> bool:
    """pywebview is installed and the WebView2 (Edge Chromium) runtime is there; never the old IE engine."""
    try:
        import webview  # noqa: F401
        from webview.platforms import winforms
        ok = bool(getattr(winforms, "is_chromium", False))
        if not ok:
            log.warning("WebView2 runtime not found: Edge --app window")
        return ok
    except Exception as e:
        log.warning("own window not available (%s): Edge --app window", e)
        return False


def run(url: str, title: str, icon, storage, hidden: bool = False, closing=None):
    """Creates the window and runs its loop on this (main) thread until the window is destroyed."""
    global _win, _visible, _shown_once
    import webview
    _set_app_id(title)
    _win = webview.create_window(title, url, hidden=hidden, maximized=not hidden, text_select=True,
                                 min_size=(640, 480), background_color="#121316")
    _visible = _shown_once = not hidden

    def on_closing():
        global _visible
        if closing is not None and closing() is False:
            return False
        _visible = False
        return True

    _win.events.closing += on_closing
    _win.events.shown += lambda: _set_icon(icon)
    _ended.clear()
    try:
        webview.start(gui="edgechromium", private_mode=False, storage_path=str(storage), icon=str(icon))
    finally:
        _ended.set()
    log.info("window loop ended")


def _set_app_id(title):
    """Own taskbar identity: without it Windows groups the window under pythonw.exe and shows its icon."""
    try:
        app_id = "VAJB." + re.sub(r"[^A-Za-z0-9]", "", title.encode("ascii", "ignore").decode()) or "VAJB.App"
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(app_id)
    except Exception as e:
        log.warning("app id: %s", e)


def _set_icon(icon):
    """pywebview on Windows takes the window icon from the .exe (Python): put the app's .ico on it."""
    try:
        hwnd = int(_win.native.Handle.ToInt64())
        u = ctypes.windll.user32
        u.LoadImageW.restype = ctypes.c_void_p
        u.SendMessageW.argtypes = [ctypes.c_void_p, ctypes.c_uint, ctypes.c_void_p, ctypes.c_void_p]
        for kind, size in ((1, 48), (0, 16)):  # ICON_BIG (taskbar, Alt+Tab), ICON_SMALL (title bar)
            h = u.LoadImageW(None, str(icon), 1, size, size, 0x10)  # IMAGE_ICON, LR_LOADFROMFILE
            if h:
                u.SendMessageW(hwnd, 0x80, kind, h)  # WM_SETICON
    except Exception as e:
        log.warning("window icon: %s", e)


def _hwnd():
    try:
        return int(_win.native.Handle.ToInt64())
    except Exception as e:
        log.warning("window handle: %s", e)
        return 0


def _front(hwnd, maximize):
    """Restore / maximize and put the window in front. SetForegroundWindow from a background process only flashes
    the taskbar button, so the thread input is joined with the current foreground window for that one call."""
    from ctypes import wintypes
    u, k = ctypes.windll.user32, ctypes.windll.kernel32
    u.GetForegroundWindow.restype = wintypes.HWND
    u.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.c_void_p]
    for f in (u.ShowWindow, u.SetForegroundWindow, u.BringWindowToTop, u.IsIconic, u.IsZoomed, u.SetActiveWindow):
        f.argtypes = [wintypes.HWND] + ([ctypes.c_int] if f is u.ShowWindow else [])
    if maximize:
        u.ShowWindow(hwnd, 3)                              # SW_MAXIMIZE
    elif u.IsIconic(hwnd):
        u.ShowWindow(hwnd, 9)                              # SW_RESTORE
    fg = u.GetForegroundWindow()
    if fg == hwnd:
        return True
    me = k.GetCurrentThreadId()
    other = u.GetWindowThreadProcessId(fg, None) if fg else 0
    joined = bool(other and other != me and u.AttachThreadInput(me, other, True))
    try:
        u.BringWindowToTop(hwnd)
        u.SetForegroundWindow(hwnd)
        u.SetActiveWindow(hwnd)
    finally:
        if joined:
            u.AttachThreadInput(me, other, False)
    if u.GetForegroundWindow() != hwnd:                    # last resort: a key press gives the process the right
        u.keybd_event(0x12, 0, 0, 0)                       # Alt down / up
        u.keybd_event(0x12, 0, 2, 0)
        u.SetForegroundWindow(hwnd)
    ok = u.GetForegroundWindow() == hwnd
    if not ok:
        log.warning("window not in front (Windows kept the focus elsewhere)")
    return ok


def show(maximize: bool = False):
    """Shows the window in front; maximize=True also maximizes it (a file was opened from Windows)."""
    global _visible, _shown_once
    if not _win:
        return False
    _win.show()
    if not _shown_once:
        maximize = True
        _shown_once = True
    _visible = True
    h = _hwnd()
    if h:
        try:
            _front(h, maximize)
        except Exception as e:
            log.warning("front: %s", e)
    elif maximize:
        _win.maximize()
    return True


def allow_foreground(pid=None):
    """Called by a process Windows started in the foreground (double click): lets the running app (pid, or any
    process when None) take the focus with show(). Without it Windows keeps the focus on Explorer."""
    try:
        ctypes.windll.user32.AllowSetForegroundWindow(int(pid) if pid else -1)   # ASFW_ANY = -1
    except Exception as e:
        log.warning("allow foreground: %s", e)


def hide():
    global _visible
    if _win:
        _win.hide()
        _visible = False


def visible() -> bool:
    return bool(_win) and _visible


def destroy():
    """Closes the window and ends its loop (run() returns). Never waits more than ~6 s. False if it did not close."""
    global _visible
    if not _win:
        return True
    _visible = False

    def _do():
        try:
            _win.destroy()
        except Exception as e:
            log.warning("destroy: %s", e)

    for i in range(3):
        threading.Thread(target=_do, name="window-destroy", daemon=True).start()
        if _ended.wait(2):
            return True
        if i < 2:
            log.info("window not closed yet, destroy again (%d)", i + 2)
    log.warning("window did not close")
    return False


def js(code: str):
    """Runs JavaScript in the window without waiting for it (safe from any thread)."""
    if _win:
        threading.Thread(target=lambda: _win.evaluate_js(code), name="window-js", daemon=True).start()
