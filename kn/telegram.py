"""Telegram bot: alerts with a photo and buttons, /status and /slika from the phone.

Only outgoing connections (long polling) - nothing on the printer PC is opened to the internet.
The token lives in .env (F6) and is never written to the log: errors are scrubbed of it.
The first group that sends /start is bound (never a private chat); every other chat is ignored.
"""
import html
import json
import os
import re
import threading
import time
import urllib.error
import urllib.request
import uuid

from . import applog

log = applog.get("telegram")
API = os.environ.get("KN_TG_API", "https://api.telegram.org") + "/bot{}/{}"
_TAGS = re.compile(r"</?(?:b|i|u|s|code|pre|a)(?:\s[^>]*)?>")


class TgError(RuntimeError):
    """Telegram answered ok=false: error_code and retry_after (429) decide whether to send again."""
    def __init__(self, desc, code=0, retry_after=0):
        super().__init__(desc)
        self.code, self.retry_after = code, retry_after


class Bot:
    RETRY_WAIT = (2, 5, 15)  # s between attempts after a timeout / 5xx (L1, QA 05.12)

    def __init__(self, token, get_chat, set_chat, on_command, on_button):
        self.token = token
        self.get_chat, self.set_chat = get_chat, set_chat
        self.on_command, self.on_button = on_command, on_button
        self.offset = 0
        self.ok = False        # polling reaches Telegram (getMe / getUpdates)
        self.send_ok = True    # the last message went out (K2, QA 05.12)
        self.name = ""
        self._stop = False
        self.seen_file = None  # set by the launcher: data/tg_sve.json, ids of messages in the group (/ocistichat)
        self._seen_lock = threading.Lock()
        if token:
            threading.Thread(target=self._poll, name="telegram", daemon=True).start()
        else:
            log.warning("no TELEGRAM_TOKEN in .env, alerts go only to the page")

    def _migrate(self, new_id):
        old = self.get_chat()
        if old and str(old) != str(new_id):
            log.warning("group moved to supergroup: %s -> %s", old, new_id)
            self.set_chat(new_id, "")

    def stop(self):
        self._stop = True

    def connected(self) -> bool:
        """For the header: green only while Telegram answers and alerts go out."""
        return self.ok and self.send_ok

    def _scrub(self, e) -> str:
        return str(e).replace(self.token, "<token>") if self.token else str(e)

    def _call(self, method, data=None, files=None, timeout=20):
        url = API.format(self.token, method)
        if files:
            b = uuid.uuid4().hex
            body = b""
            for k, v in (data or {}).items():
                body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
            for k, (fname, content) in files.items():
                body += (f'--{b}\r\nContent-Disposition: form-data; name="{k}"; filename="{fname}"\r\n'
                         f"Content-Type: image/jpeg\r\n\r\n").encode() + content + b"\r\n"
            body += f"--{b}--\r\n".encode()
            req = urllib.request.Request(url, body, {"Content-Type": f"multipart/form-data; boundary={b}"})
        else:
            req = urllib.request.Request(url, json.dumps(data or {}).encode(), {"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                d = json.loads(r.read())
        except urllib.error.HTTPError as e:
            try:
                d = json.loads(e.read())
            except Exception:
                d = {"ok": False, "description": f"HTTP {e.code}"}
        if not d.get("ok"):
            new = (d.get("parameters") or {}).get("migrate_to_chat_id")
            if new:  # group became a supergroup (e.g. after making the bot an admin): new chat id
                self._migrate(new)
            raise TgError(d.get("description", "telegram error"), int(d.get("error_code") or 0),
                          int((d.get("parameters") or {}).get("retry_after") or 0))
        return d.get("result")

    # -- sending --
    def send(self, text, photo: bytes | None = None, buttons=None) -> int:
        """-> message_id (0 = not sent). An alert must not be lost on one failed call: 429 waits retry_after,
        timeout / 5xx / broken answer waits RETRY_WAIT, a parse error is sent once more as plain text."""
        if not (self.token and self.get_chat()):
            return 0
        html_mode, migrated = True, False
        for attempt in range(len(self.RETRY_WAIT) + 1):
            try:
                mid = self._send_once(text if html_mode else html.unescape(_TAGS.sub("", text)), photo, buttons, html_mode)
                self._remember(mid)
                self.send_ok = True
                return mid
            except TgError as e:
                err = self._scrub(e)
                if "upgraded to a supergroup" in err and not migrated:
                    migrated, wait = True, 0  # chat id was just updated by _migrate: send once more
                elif e.code == 400 and "parse entities" in err and html_mode:
                    html_mode, wait = False, 0
                elif e.code == 429:
                    wait = min(e.retry_after or self.RETRY_WAIT[min(attempt, len(self.RETRY_WAIT) - 1)], 60)
                elif e.code >= 500 or not e.code:
                    wait = self.RETRY_WAIT[min(attempt, len(self.RETRY_WAIT) - 1)]
                else:
                    log.error("send failed: %s", err)
                    self.send_ok = False
                    return 0
            except Exception as e:  # timeout, connection, broken JSON: try again
                err, wait = self._scrub(e), self.RETRY_WAIT[min(attempt, len(self.RETRY_WAIT) - 1)]
            if attempt == len(self.RETRY_WAIT):
                break
            log.warning("send attempt %d failed: %s; again in %s s", attempt + 1, err, wait)
            time.sleep(wait)
        log.error("send failed after %d attempts: %s", len(self.RETRY_WAIT) + 1, err)
        self.send_ok = False
        return 0

    def _send_once(self, text, photo, buttons, html_mode) -> int:
        chat = self.get_chat()
        mode = {"parse_mode": "HTML"} if html_mode else {}
        if photo:
            d = {"chat_id": chat, "caption": text, **mode}
            if buttons:
                d["reply_markup"] = json.dumps({"inline_keyboard": buttons})
            r = self._call("sendPhoto", d, {"photo": ("slika.jpg", photo)}, timeout=60)
        else:
            d = {"chat_id": chat, "text": text, **mode, "link_preview_options": {"is_disabled": True}}
            if buttons:
                d["reply_markup"] = {"inline_keyboard": buttons}
            r = self._call("sendMessage", d)
        return int((r or {}).get("message_id") or 1)

    def group_link(self):
        """Link that opens the group: its invite link (the bot needs to be an admin to create one)."""
        chat = self.get_chat()
        if not (self.token and chat):
            return ""
        try:
            info = self._call("getChat", {"chat_id": chat})
            if info.get("title"):
                self.title = info["title"]
            if info.get("username"):
                return f"https://t.me/{info['username']}"
            if info.get("invite_link"):
                return info["invite_link"]
            # an extra link (createChatInviteLink), so the group's own invite link is never revoked
            r = self._call("createChatInviteLink", {"chat_id": chat, "name": "Košnica Nadzor"})
            return (r or {}).get("invite_link", "")
        except Exception as e:
            log.info("no group link: %s", self._scrub(e))
            return ""

    # ---------- every message in the group, for /ocistichat (Telegram lets a bot delete only < 48 h) ----------
    KEEP_S = 48 * 3600

    def _seen(self) -> dict:
        try:
            d = json.loads(self.seen_file.read_text(encoding="utf-8"))
            return d if isinstance(d, dict) else {}
        except (OSError, ValueError, AttributeError):
            return {}

    def _remember(self, mid, t=None):
        if not (self.seen_file and mid and mid > 1):
            return
        with self._seen_lock:
            now = time.time()
            d = {k: v for k, v in self._seen().items() if now - v < self.KEEP_S}
            d[str(mid)] = t or now
            tmp = self.seen_file.with_suffix(".cuva")
            try:
                tmp.write_text(json.dumps(d), encoding="utf-8")
                os.replace(tmp, self.seen_file)
            except OSError as e:
                log.warning("message id not remembered: %s", e)

    def seen_ids(self):
        now = time.time()
        return [int(k) for k, v in self._seen().items() if now - v < self.KEEP_S]

    def wipe(self):
        """Deletes every remembered message of the last 48 h (the bot's and, as an admin, everyone's).
        -> (deleted, tried)."""
        with self._seen_lock:
            ids = [int(k) for k, v in self._seen().items() if time.time() - v < self.KEEP_S]
            try:
                self.seen_file.unlink(missing_ok=True)
            except OSError as e:
                log.warning("tg_sve.json not cleared: %s", e)
        n = self.delete(sorted(ids, reverse=True))
        log.info("chat wiped: %d/%d messages deleted", n, len(ids))
        return n, len(ids)

    def delete(self, msg_ids) -> int:
        """Deletes the bot's messages (Telegram allows it for 48 h). -> how many were deleted."""
        chat, n = self.get_chat(), 0
        for m in msg_ids:
            try:
                self._call("deleteMessage", {"chat_id": chat, "message_id": m})
                n += 1
            except Exception as e:
                log.info("delete %s: %s", m, self._scrub(e))
        return n

    def edit_buttons(self, msg_id, buttons):
        chat = self.get_chat()
        if not (self.token and chat and msg_id):
            return
        try:
            self._call("editMessageReplyMarkup", {"chat_id": chat, "message_id": msg_id,
                                                  "reply_markup": {"inline_keyboard": buttons or []}})
        except Exception as e:
            if "not modified" not in str(e):
                log.warning("edit buttons: %s", self._scrub(e))

    def answer(self, cq_id, text):
        try:
            self._call("answerCallbackQuery", {"callback_query_id": cq_id, "text": text[:190]})
        except Exception as e:
            log.warning("answerCallbackQuery: %s", self._scrub(e))

    # -- receiving --
    def _poll(self):
        back = 3
        while not self._stop:
            try:
                if not self.ok:
                    me = self._call("getMe")
                    self.name = me.get("username", "")
                    self.ok = self.send_ok = True
                    log.info("bot @%s connected", self.name)
                    try:
                        self._call("setMyCommands", {"commands": [
                            {"command": "status", "description": "Stanje štampača"},
                            {"command": "slika", "description": "Slika sa kamera"},
                            {"command": "strana", "description": "Link strane nadzora"},
                            {"command": "ocistichat", "description": "Obriši poruke iz grupe (poslednjih 48 h)"}]})
                    except Exception as e:
                        log.warning("setMyCommands: %s", self._scrub(e))
                ups = self._call("getUpdates", {"offset": self.offset, "timeout": 25,
                                                "allowed_updates": ["message", "callback_query"]}, timeout=40)
                back = 3
                for u in ups:
                    self.offset = u["update_id"] + 1
                    self._handle(u)
            except Exception as e:
                if self.ok:
                    log.warning("poll error: %s", self._scrub(e))
                self.ok = False  # K2: Telegram not reachable - the header shows it; getMe again when it answers
                time.sleep(back)
                back = min(back * 2, 60)

    def _handle(self, u):
        if "callback_query" in u:
            cq = u["callback_query"]
            chat = cq.get("message", {}).get("chat", {}).get("id")
            if str(chat) != str(self.get_chat()):
                self.answer(cq["id"], "Nije dozvoljeno.")
                return
            who = cq.get("from", {}).get("first_name", "?")
            reply = self.on_button(cq.get("data", ""), who, cq.get("message", {}).get("message_id"))
            self.answer(cq["id"], reply or "Primljeno.")
            return
        msg = u.get("message") or {}
        text = (msg.get("text") or "").strip()
        chat = msg.get("chat", {})
        if msg.get("migrate_to_chat_id") and str(chat.get("id")) == str(self.get_chat()):
            self._migrate(msg["migrate_to_chat_id"])
            return
        if msg.get("migrate_from_chat_id") and str(msg["migrate_from_chat_id"]) == str(self.get_chat()):
            self._migrate(chat.get("id"))
            return
        if self.get_chat() and str(chat.get("id")) == str(self.get_chat()):
            self._remember(msg.get("message_id"))  # people's messages too: /ocistichat clears the whole group
        if not text.startswith("/"):
            return
        cmd = text.split()[0].split("@")[0][1:].lower()
        if not self.get_chat():
            if cmd == "start" and chat.get("type") not in ("group", "supergroup"):
                log.info("ignored /start from %s chat %s: only a group is bound", chat.get("type"), chat.get("id"))
            elif cmd == "start":
                self.set_chat(chat["id"], chat.get("title") or chat.get("first_name") or "")
                log.info("bound to chat %s (%s)", chat["id"], chat.get("type"))
                self.send("Košnica Nadzor je povezan. Komande: /status, /slika, /strana, /ocistichat")
            return
        if str(chat.get("id")) != str(self.get_chat()):
            log.info("ignored command from other chat %s", chat.get("id"))
            return
        self.on_command(cmd)
