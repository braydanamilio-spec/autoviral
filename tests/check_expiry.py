#!/usr/bin/env python3
"""Slow-burn risks that no deploy gate sees: TLS certificate expiry, domain registration expiry, DNS records
(Search Console / Bing verification, SPF). Stdlib only, no secrets. Exit 1 on a hard problem; warnings are ::warning::."""
import datetime as dt, json, socket, ssl, sys, urllib.request

HOSTS = ["aistepguide.com", "www.aistepguide.com", "media.aistepguide.com"]
DOMAIN = "aistepguide.com"
TLS_MIN_DAYS, DOMAIN_MIN_DAYS = 14, 45
bad = []


def err(title, msg):
    print("::error title=%s::%s" % (title, msg)); bad.append(title)


def tls(host):
    ctx = ssl.create_default_context()
    with socket.create_connection((host, 443), timeout=15) as s, ctx.wrap_socket(s, server_hostname=host) as t:
        c = t.getpeercert()
    left = (dt.datetime.strptime(c["notAfter"], "%b %d %H:%M:%S %Y %Z") - dt.datetime.utcnow()).days
    print("tls %-26s %3d days left" % (host, left))
    if left < TLS_MIN_DAYS:
        err("tls expiring", "%s certificate expires in %d days" % (host, left))


def get(url, accept="application/json"):
    r = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": "site-expiry-watch"})
    return json.load(urllib.request.urlopen(r, timeout=20))


def registration():
    try:
        d = get("https://rdap.verisign.com/com/v1/domain/" + DOMAIN)
        exp = [e["eventDate"] for e in d.get("events", []) if e.get("eventAction") == "expiration"][0]
        left = (dt.datetime.fromisoformat(exp.replace("Z", "+00:00")) - dt.datetime.now(dt.timezone.utc)).days
    except Exception as e:   # a lookup outage must not turn the site red
        print("::warning title=domain expiry unknown::RDAP lookup failed: %s" % e); return
    print("domain %s registration %d days left" % (DOMAIN, left))
    if left < DOMAIN_MIN_DAYS:
        err("domain expiring", "%s registration expires in %d days; renew and enable auto-renew" % (DOMAIN, left))


def txt():
    try:
        d = get("https://cloudflare-dns.com/dns-query?name=%s&type=TXT" % DOMAIN, "application/dns-json")
        recs = [a["data"] for a in d.get("Answer", [])]
    except Exception as e:
        print("::warning title=dns unknown::DoH lookup failed: %s" % e); return
    for needle, what in (("google-site-verification", "Search Console verification"), ("v=spf1", "SPF")):
        if not any(needle in r for r in recs):
            err("dns record missing", "TXT %s (%s) is gone from %s" % (needle, what, DOMAIN))
    print("dns TXT ok (%d records)" % len(recs))


for h in HOSTS:
    try:
        tls(h)
    except Exception as e:
        err("tls unreachable", "%s: %s" % (h, e))
registration(); txt()
sys.exit(1 if bad else 0)
