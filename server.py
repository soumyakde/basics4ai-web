"""Static file server for the Basics4AI research site (Railway copy).

A thin wrapper around http.server that:
  1. adds a Cache-Control header to every response. Plain http.server sends
     none at all, so browsers fall back to heuristic caching and can keep
     serving a stale page/asset to a returning visitor long after a deploy
     changes it. "no-cache" still lets the browser cache the response, but
     forces a revalidation (a cheap conditional GET) on every use.
  2. shows a short notice at the top of every HTML page when the site is
     opened on any address other than basics4ai.org, pointing to the official
     address, and tells search engines which address is the official one
     (Link: rel="canonical"). The files themselves are not changed, so the
     copy on basics4ai.org (a separate web host that does not use this file)
     stays identical.
"""
import html
import os
import re
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

OFFICIAL_HOSTS = {"basics4ai.org", "www.basics4ai.org"}
OFFICIAL_URL = "https://basics4ai.org"

NOTICE = (
    '<div id="official-site-notice" role="note" style="background:#FFE9CF;color:#1B1A17;'
    'text-align:center;font:600 14px/1.45 system-ui,Segoe UI,Arial,sans-serif;'
    'padding:10px 16px;border-bottom:1px solid #E6C79B;">'
    "This is a working copy of the site. The official site is "
    '<a href="{url}" style="color:#0B4F24;text-decoration:underline;">basics4ai.org</a>.'
    "</div>"
)
BODY_TAG = re.compile(rb"<body[^>]*>", re.IGNORECASE)


class NoCacheHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def do_GET(self):
        path = self.path.split("?", 1)[0].split("#", 1)[0]
        if path.endswith("/"):
            path += "index.html"
        host = (self.headers.get("Host") or "").split(":")[0].lower()
        if path.endswith(".html") and host not in OFFICIAL_HOSTS:
            fs_path = self.translate_path(path)
            if os.path.isfile(fs_path):
                with open(fs_path, "rb") as fh:
                    body = fh.read()
                official = OFFICIAL_URL + html.escape(path, quote=True)
                notice = NOTICE.format(url=official).encode("utf-8")
                body, n = BODY_TAG.subn(lambda m: m.group(0) + notice, body, count=1)
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.send_header("Link", '<%s>; rel="canonical"' % (OFFICIAL_URL + path))
                self.end_headers()
                self.wfile.write(body)
                return
        super().do_GET()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    ThreadingHTTPServer(("0.0.0.0", port), NoCacheHandler).serve_forever()
