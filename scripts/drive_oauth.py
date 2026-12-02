#!/usr/bin/env python3
"""One-time Drive consent (drive.file). Prints NOTHING secret: writes the refresh token to the file given as argv[1] (mode 600). Port 53682."""
import http.server, json, os, sys, urllib.parse, urllib.request, webbrowser
cid, sec, out = os.environ["GDRIVE_CLIENT_ID"], os.environ["GDRIVE_CLIENT_SECRET"], sys.argv[1]
PORT = 53682; RED = f"http://localhost:{PORT}"
url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode({"client_id": cid, "redirect_uri": RED, "response_type": "code", "scope": "https://www.googleapis.com/auth/drive.file", "access_type": "offline", "prompt": "consent"})
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        c = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query).get("code")
        if not c: self.send_response(404); self.end_headers(); return
        try:
            tok = json.load(urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", data=urllib.parse.urlencode({"code": c[0], "client_id": cid, "client_secret": sec, "redirect_uri": RED, "grant_type": "authorization_code"}).encode()), timeout=30))
            fd = os.open(out, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600); os.write(fd, tok["refresh_token"].encode()); os.close(fd); m = "OK - you can close this tab and return to Terminal."
        except Exception as e: m = "FAILED: " + str(e)[:120]
        self.send_response(200); self.send_header("Content-Type", "text/plain"); self.end_headers(); self.wfile.write(m.encode()); self.server.done = True
s = http.server.HTTPServer(("127.0.0.1", PORT), H); s.done = False; s.timeout = 1
print("Opening browser: sign in with the Google account that owns the Drive, then click Allow."); webbrowser.open(url)
import time; t = time.time()
while not s.done and time.time() - t < 300: s.handle_request()
sys.exit(0 if os.path.exists(out) and os.path.getsize(out) else 1)
