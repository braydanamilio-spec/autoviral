#!/usr/bin/env python3
"""Refresh / check the 5 Facebook Page tokens (stdlib only). NEVER prints token or secret values.

Refresh (local, owner first pastes FB_APP_SECRET + a short-lived FB_USER_TOKEN into .env):
  python3 scripts/fb_tokens_refresh.py            # exchange -> long-lived user token -> /me/accounts
                                                  # -> FB_PAGE_TOKEN_<LANG> in .env (chmod 600)
                                                  # -> gh secret set (page tokens + FB_APP_ID/FB_APP_SECRET)
                                                  # -> debug_token per page -> delete FB_USER_TOKEN from .env
  python3 scripts/fb_tokens_refresh.py --no-gh    # same, skip GitHub secrets

Check only (local or CI, used by .github/workflows/fb-token-check.yml):
  python3 scripts/fb_tokens_refresh.py --check [--warn-days 14]   # exit 1 if any token invalid / expiring soon

Page tokens derived from a LONG-lived user token have expires_at == 0 (never expire) unless the owner
changes password, removes the app or loses the Page role.
"""
import argparse, json, os, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_PATH = os.path.join(R, ".env")
G = "https://graph.facebook.com/v21.0"
LANGS = ["PT_BR", "EN", "DE", "FR", "VI", "ES", "ID", "HI", "JA"]
REPO = "braydanamilio-spec/autoviral"


def read_env():
    d = {}
    if os.path.exists(ENV_PATH):
        for ln in open(ENV_PATH, encoding="utf-8"):
            if "=" in ln and not ln.lstrip().startswith("#"):
                k, v = ln.rstrip("\n").split("=", 1)
                d[k.strip()] = v.strip().strip('"').strip("'")
    for k, v in os.environ.items():          # CI: secrets come in as env vars
        if k.startswith("FB_") and v: d[k] = v
    return d


def write_env(set_kv, delete=()):
    lines = open(ENV_PATH, encoding="utf-8").read().split("\n") if os.path.exists(ENV_PATH) else []
    drop = set(set_kv) | set(delete)
    out = [ln for ln in lines if ln.split("=", 1)[0].strip() not in drop]
    while out and out[-1] == "": out.pop()
    out += [f"{k}={v}" for k, v in set_kv.items()]
    fd = os.open(ENV_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f: f.write("\n".join(out) + "\n")
    os.chmod(ENV_PATH, 0o600)


SECRETS = []   # every secret value seen; scrubbed from any error text


def get(path, params):
    url = f"{G}/{path}?{urllib.parse.urlencode(params)}"
    try:
        with urllib.request.urlopen(url, timeout=60) as r: txt = r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e: txt = e.read().decode("utf-8", "replace")
    except Exception as e: return {"error": {"message": f"network: {type(e).__name__}"}}
    try: return json.loads(txt)
    except ValueError: return {"error": {"message": "non-JSON response"}}


def err(j):
    e = j.get("error") or {}
    msg = f"{e.get('code', '?')}/{e.get('error_subcode', '-')} {e.get('message', '')}"
    for s in SECRETS:
        if s: msg = msg.replace(s, "***")
    return msg[:200]


def need(env, *keys):
    miss = [k for k in keys if not env.get(k)]
    if miss: sys.exit(f"missing in .env: {', '.join(miss)} (see docs/FACEBOOK-TOKENS.md)")


def debug(env, token):
    app_tok = f"{env['FB_APP_ID']}|{env['FB_APP_SECRET']}"
    SECRETS.append(app_tok)
    j = get("debug_token", {"input_token": token, "access_token": app_tok})
    return j.get("data") or {"is_valid": False, "error": {"message": err(j)}}


def check(env, warn_days):
    need(env, "FB_APP_ID", "FB_APP_SECRET")
    bad = 0
    for L in LANGS:
        tok = env.get(f"FB_PAGE_TOKEN_{L}")
        if not tok: print(f"{L:6} MISSING"); bad += 1; continue
        SECRETS.append(tok)
        d = debug(env, tok)
        exp = int(d.get("expires_at") or 0)
        left = (exp - time.time()) / 86400 if exp else None
        ok = bool(d.get("is_valid")) and (left is None or left > warn_days)
        pid_ok = str(d.get("profile_id") or "") in ("", env.get(f"FB_PAGE_ID_{L}", ""))
        print(f"{L:6} is_valid={d.get('is_valid')} expires_at==0={exp == 0}"
              + (f" days_left={left:.1f}" if left is not None else "")
              + ("" if pid_ok else " PAGE_ID_MISMATCH")
              + (f" err={d['error'].get('message', '')[:120]}" if isinstance(d.get("error"), dict) else ""))
        if not ok or not pid_ok: bad += 1
    print("OK" if not bad else f"FAIL: {bad} page token(s) need refresh -> docs/FACEBOOK-TOKENS.md")
    return 1 if bad else 0


def gh_set(name, value):
    r = subprocess.run(["gh", "secret", "set", name, "-R", REPO], input=value.encode(),
                       stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    return r.returncode == 0


def refresh(env, use_gh):
    need(env, "FB_APP_ID", "FB_APP_SECRET", "FB_USER_TOKEN")
    SECRETS.extend([env["FB_APP_SECRET"], env["FB_USER_TOKEN"]])
    j = get("oauth/access_token", {"grant_type": "fb_exchange_token", "client_id": env["FB_APP_ID"],
                                   "client_secret": env["FB_APP_SECRET"], "fb_exchange_token": env["FB_USER_TOKEN"]})
    long_user = j.get("access_token")
    if not long_user: sys.exit(f"exchange failed: {err(j)}")
    SECRETS.append(long_user)
    print(f"long-lived user token ok (len {len(long_user)})")

    j = get("me/accounts", {"fields": "id,name,access_token", "limit": 100, "access_token": long_user})
    if "data" not in j: sys.exit(f"/me/accounts failed: {err(j)}")
    by_id = {p["id"]: p for p in j["data"]}
    new, missing = {}, []
    for L in LANGS:
        pid = env.get(f"FB_PAGE_ID_{L}")
        p = by_id.get(pid or "")
        if not p or not p.get("access_token"): missing.append(L); continue
        new[f"FB_PAGE_TOKEN_{L}"] = p["access_token"]; SECRETS.append(p["access_token"])
        print(f"{L:6} {p.get('name', '?')}: token len {len(p['access_token'])}")
    if missing: print(f"NOT in /me/accounts (tick these Pages in the consent dialog): {', '.join(missing)}")
    if not new: sys.exit("no page tokens obtained")

    write_env(new)
    env.update(new)
    print(f".env updated ({len(new)} page tokens, chmod 600)")

    fails = check(env, 14)
    if fails == 0 and not missing:
        write_env({}, delete=["FB_USER_TOKEN"])
        print("FB_USER_TOKEN removed from .env")
    else:
        print("kept FB_USER_TOKEN in .env for a retry")

    if use_gh:
        names = list(new) + ["FB_APP_ID", "FB_APP_SECRET"] + [f"FB_PAGE_ID_{L}" for L in LANGS if env.get(f"FB_PAGE_ID_{L}")]
        res = {n: gh_set(n, env[n]) for n in names}
        okn = [n for n, v in res.items() if v]
        print(f"gh secrets set: {len(okn)}/{len(names)}" + ("" if len(okn) == len(names)
              else f" FAILED: {', '.join(n for n, v in res.items() if not v)}"))
    return fails or (1 if missing else 0)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--warn-days", type=float, default=14)
    ap.add_argument("--no-gh", action="store_true")
    a = ap.parse_args()
    env = read_env()
    sys.exit(check(env, a.warn_days) if a.check else refresh(env, not a.no_gh))
