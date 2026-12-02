#!/usr/bin/env python3
"""Catch the OAuth redirect on localhost, exchange the code for a refresh token and store it in .env.
The code/token never go through chat. Usage: python3 yt_oauth_catch.py PT_BR [port]"""
import http.server, json, os, sys, urllib.parse, urllib.request

KEY = sys.argv[1]; PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 53682
ENV = os.path.join(os.path.dirname(__file__), "..", ".env")

def _hint():
    if os.environ.get("YT_LOGIN_HINT"): return os.environ["YT_LOGIN_HINT"]
    try:
        for l in open(ENV):
            if l.startswith("YT_LOGIN_HINT="): return l.strip().split("=", 1)[1]
    except OSError: pass
    return ""
env = dict(l.rstrip("\n").split("=", 1) for l in open(ENV) if "=" in l and not l.startswith("#"))

CID = env.get(f"YT_CLIENT_ID_{KEY}") or env["YT_CLIENT_ID"]       # per-channel client, fallback shared
SEC = env.get(f"YT_CLIENT_SECRET_{KEY}") or env["YT_CLIENT_SECRET"]
SCOPES = "https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube https://www.googleapis.com/auth/youtube.force-ssl"
AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode({"client_id": CID, "redirect_uri": f"http://localhost:{PORT}", "response_type": "code",
    "scope": SCOPES, "access_type": "offline", "prompt": "consent", "login_hint": _hint()})

class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        if "code" not in q:
            self.send_response(404); self.end_headers(); return
        body = urllib.parse.urlencode({"code": q["code"][0], "client_id": CID, "client_secret": SEC,
                                       "redirect_uri": f"http://localhost:{PORT}", "grant_type": "authorization_code"}).encode()
        try:
            tok = json.load(urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", data=body), timeout=30))
            rt = tok.get("refresh_token")
            if not rt: raise RuntimeError("no refresh_token in response")
            lines = [l for l in open(ENV).read().splitlines() if not l.startswith(f"YT_REFRESH_TOKEN_{KEY}=")]
            lines.append(f"YT_REFRESH_TOKEN_{KEY}={rt}")
            open(ENV, "w").write("\n".join(lines) + "\n"); os.chmod(ENV, 0o600)
            msg = f"OK: YT_REFRESH_TOKEN_{KEY} saved to .env. You can close this tab."; print("saved", KEY, flush=True)
        except Exception as e:
            msg = f"FAILED: {e}"; print("failed:", e, flush=True)
        self.send_response(200); self.send_header("Content-Type", "text/plain"); self.end_headers(); self.wfile.write(msg.encode())
        self.server.done = True

s = http.server.HTTPServer(("127.0.0.1", PORT), H); s.done = False; s.timeout = 1
print("listening", PORT, flush=True)
open(os.path.join(os.path.dirname(__file__), "..", "out", f"yt-auth-url.{KEY}.txt"), "w").write(AUTH_URL)  # URL holds only the public client id; Claude opens it in Chrome
print(f"consent URL written to out/yt-auth-url.{KEY}.txt (client {'per-channel' if env.get('YT_CLIENT_ID_'+KEY) else 'shared'})", flush=True)
import time; t0 = time.time()
while not s.done and time.time() - t0 < 300: s.handle_request()
