#!/usr/bin/env python3
"""Daily budgets: LLM calls + YouTube quota units (10,000/day/project; videos.insert = 1600, thumbnails.set = 50, captions.insert = 400).
data/budget.json (committed, tiny). plan_day() decides which approved artifacts upload today, breaking Shorts first.
Usage: budget.py plan [--now ISO]   (prints the plan from data/index.json)   |   budget.py --selftest"""
from __future__ import annotations
import os, sys
from datetime import timedelta
import common as C

BF = os.path.join(C.DATA, "budget.json")
# YouTube quota resets at midnight Pacific; use UTC-8 as a safe approximation
def day_key(now=None): return (now or C.now()).astimezone(C.timezone(timedelta(hours=-8))).strftime("%Y-%m-%d")
PRIME = {"pt-BR": "00:00", "en": "17:00", "de": "16:00", "fr": "17:00", "vi": "13:00"}   # UTC prime-time slot per channel


def _load(now=None):
    b = C.load(BF, {})
    return b if b.get("date") == day_key(now) else {"date": day_key(now), "llm_calls": 0, "uploads": []}


def can_draft(calls, breaking=False, now=None):
    cfg = C.load(os.path.join(C.ROOT, "config.json"))["budget"]
    cap = cfg["max_llm_calls_per_day"] + (8 if breaking else 0)
    return _load(now)["llm_calls"] + calls <= cap


def note_llm(calls, now=None):
    b = _load(now); b["llm_calls"] += calls; C.save_if_changed(BF, b)


def note_upload(kind, lang, units, now=None):
    b = _load(now); b["uploads"].append({"kind": kind, "lang": lang, "units": units}); C.save_if_changed(BF, b)


def cost(kind, cfg, thumb=True, captions=False):
    u = cfg["units"]
    return u["videos.insert"] + (u["thumbnails.set"] if (kind == "long" and thumb) else 0) + (u["captions.insert"] if captions else 0)


def plan_day(approved, now=None, used_units=None, used_uploads=None, captions=False):
    """approved: [{story_id,key,lang,kind,priority,score}] (article items are not uploads). Returns [{...,units,publish_at}]."""
    now = now or C.now()
    cfg = C.load(os.path.join(C.ROOT, "config.json"))["budget"]
    b = _load(now)
    used_u = sum(x["units"] for x in b["uploads"]) if used_units is None else used_units
    used_n = len(b["uploads"]) if used_uploads is None else used_uploads
    guard = cfg["youtube_guard_uploads_per_day"]
    normal_cap = guard - cfg["reserve_for_breaking_uploads"]
    ordn = now.toordinal()
    order = C.LANGS
    vids = [a for a in approved if a["kind"] in ("short", "long")]
    # breaking first (Shorts before Longs), then by score; rotate languages so every channel gets its turn
    vids.sort(key=lambda a: (a["priority"] != "breaking", a["kind"] != "short" if a["priority"] == "breaking" else 0,
                             (order.index(a["lang"]) - ordn) % len(order), -a["score"]))
    plan, n_normal = [], 0
    langs_today = {}
    for a in vids:
        u = cost(a["kind"], cfg, captions=captions)
        if used_n + len(plan) >= guard or used_u + u > cfg["youtube_units_per_day"]:
            break
        brk = a["priority"] == "breaking"
        if not brk and n_normal >= normal_cap - used_n:
            continue
        if langs_today.get(a["lang"], 0) >= 2:      # max 2 videos/day/channel (1 long + 1 short)
            continue
        if sum(1 for p in plan if p["lang"] == a["lang"] and p["kind"] == a["kind"]) or any(x["lang"] == a["lang"] and x["kind"] == a["kind"] for x in b["uploads"]):
            continue                                  # one long + one short per channel per day
        if brk:
            when = now + timedelta(minutes=30)
        else:
            h, m = PRIME[a["lang"]].split(":")
            when = now.replace(hour=int(h), minute=int(m), second=0, microsecond=0)
            if when <= now + timedelta(hours=1): when += timedelta(days=1)
            if a["kind"] == "short": when += timedelta(hours=3)
        n_normal += 0 if brk else 1
        langs_today[a["lang"]] = langs_today.get(a["lang"], 0) + 1
        plan.append({**a, "units": u, "publish_at": C.iso(when)})
        used_u += u
    return plan


def selftest():
    now = C.parse_ts("2026-12-02T09:00:00Z")
    mk = lambda l, k, p="normal", s=70: {"story_id": "s1", "key": "%s.%s" % (l, k), "lang": l, "kind": k, "priority": p, "score": s}
    appr = [mk(l, k) for l in C.LANGS for k in ("short", "long")] + [mk("de", "short", "breaking", 90)]
    plan = plan_day(appr, now, used_units=0, used_uploads=0)
    assert len(plan) <= 5 and sum(p["units"] for p in plan) <= 10000, plan
    assert plan[0]["priority"] == "breaking" and plan[0]["kind"] == "short", "breaking Short goes first"
    assert (C.parse_ts(plan[0]["publish_at"]) - now) <= timedelta(minutes=45)
    assert all(C.parse_ts(p["publish_at"]) > now + timedelta(minutes=15) for p in plan), "YouTube needs publishAt > 15 min ahead"
    assert sum(1 for p in plan if p["priority"] != "breaking") <= 4, "one slot reserved for breaking"
    assert plan_day(appr, now, used_units=8500, used_uploads=5) == [], "guard"
    p2 = plan_day([mk("en", "article")], now, 0, 0); assert p2 == []
    print("budget selftest OK -> plan:", [(p["lang"], p["kind"], p["priority"]) for p in plan])


if __name__ == "__main__":
    if "--selftest" in sys.argv: selftest()
    else:
        idx = C.load(os.path.join(C.DATA, "index.json"), {"artifacts": []})
        sc = {s["story_id"]: s for s in idx["stories"]}
        ap = [{"story_id": r["story_id"], "key": r["key"], "lang": r["lang"], "kind": r["kind"], "priority": sc[r["story_id"]]["priority"], "score": sc[r["story_id"]]["score"]}
              for r in idx["artifacts"] if r["state"] == "approved" and r["story_id"] in sc]
        for p in plan_day(ap): print(p["publish_at"], p["key"], p["story_id"], p["units"])
