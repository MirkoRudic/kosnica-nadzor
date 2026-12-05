"""VAJB localguard 1.2 - a local app's server answers only its own window (RULES.md F9). Based on Subtitis krug 30.

Any web page open in the user's browser can send requests to http://127.0.0.1:<port>:
- DNS rebinding: evil.com resolves to 127.0.0.1, the page then reads our API as "same origin" -> the Host header
  is evil.com:<port>, so only 127.0.0.1 / localhost / [::1] are allowed.
- CSRF: a page posts a form to our API -> requests must come from our own page (Origin equal to Host,
  Sec-Fetch-Site same-origin / none). 1.1: for every method, GET too - an <img> on a foreign page can call a GET
  route, and apps have GET routes that change state (PDFactory /api/inbox, /api/start). Our own window
  (WebView2, Edge --app) sends same-origin or none, and no Origin or its own on GET.
- 1.2: a link to the app clicked on another site (Telegram Web, mail) is a top-level navigation: GET with
  Sec-Fetch-Mode navigate and Sec-Fetch-Dest document. It passes only for the paths the app names in `pages`
  (e.g. ("/",) for a page reached by a link with a key, Košnica Nadzor /?k=); default none = as 1.1.
  Only for a page whose loading changes nothing (PDFactory "/" calls /api/start on load, so it gives none).

FastAPI:   import localguard; localguard.install(app, log)   (1.2: pages=("/",) lets a link from another site in)
Flask:     @app.before_request  ->  r = localguard.check(request.host, request.method,
                                       request.headers.get("Origin"), request.headers.get("Sec-Fetch-Site"))
                                       if r: return jsonify(ok=False, error="nedozvoljen zahtev"), 403
Requests without Origin and Sec-Fetch-Site (the launcher, scripts, MCP) pass: a browser always sends them.
"""
LOCAL_HOSTS = ("127.0.0.1", "localhost", "[::1]")


def check(host: str | None, method: str, origin: str | None, site: str | None,
          mode: str | None = None, dest: str | None = None, path: str = "", pages=()) -> str | None:
    """Reason to refuse, or None. Every method is checked (1.1). mode/dest = Sec-Fetch-Mode/-Dest, path without
    the query: a top-level navigation to one of `pages` passes from another site too (1.2)."""
    h = (host or "").lower()
    name = h.rsplit(":", 1)[0] if not h.endswith("]") else h
    if name not in LOCAL_HOSTS:
        return f"Host {host!r}"
    if method.upper() == "GET" and mode == "navigate" and dest == "document" and path.split("?", 1)[0] in pages:
        return None
    if site and site not in ("same-origin", "none"):
        return f"Sec-Fetch-Site {site!r}"
    if origin and origin.split("://", 1)[-1].lower() != h:
        return f"Origin {origin!r}"
    return None


def install(app, log=None, pages=()):
    """FastAPI / Starlette: refuses with 403 before any route runs."""
    from starlette.responses import JSONResponse

    @app.middleware("http")
    async def _localguard(request, call_next):
        why = check(request.headers.get("host"), request.method, request.headers.get("origin"),
                    request.headers.get("sec-fetch-site"), request.headers.get("sec-fetch-mode"),
                    request.headers.get("sec-fetch-dest"), request.url.path, pages)
        if why:
            if log:
                log.warning("refused %s %s: %s", request.method, request.url.path, why)
            return JSONResponse({"ok": False, "error": "Not allowed."}, status_code=403)
        return await call_next(request)
