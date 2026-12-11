#!/usr/bin/env python3
"""DRY-RUN publishing calendar. No upload, no TTS.

  python3 scripts/schedule_plan.py [--start 2026-12-07] [--days 7] [--reviews FILE] [--out pipeline/data/schedule/plan.json]

Each channel (and its Facebook Page) gets up to 1 long + 3 Shorts a day at local market times, >= 4.5 h apart; no two posts
anywhere closer than min_gap_minutes. Only videos the owner APPROVED (clean voiced QC, script unchanged) are placed;
everything else stays an empty slot - no filler. route=grabcast: scripts/gc_release.py (total <= grabcast.total_per_day).
own_api_turn: the separate own-Google-project path (publish-approved), at most api_uploads_per_day, rotated over channels.
"""
import argparse, datetime, json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_draft as AD
import release_gate as RG

CFG = json.load(open(os.path.join(AD.ROOT, "config/publish_schedule.json"), encoding="utf-8"))


def own_turns(channels, days, per_day):
    """{(day_index, channel): "long" | "short"}: round robin; each channel alternates long, Short."""
    turns, count = {}, {c: 0 for c in channels}
    for t in range(days * per_day):
        c = channels[t % len(channels)]
        turns[(t // per_day, c)] = "long" if count[c] % 2 == 0 else "short"
        count[c] += 1
    return turns


def free_time(want, taken, gap):
    while any(abs((want - x).total_seconds()) < gap * 60 for x in taken):
        want += datetime.timedelta(minutes=gap)
    taken.append(want)
    return want


def approved_stock(items, reviews):
    """{(lang, kind): [item]} approved by the owner and still publishable."""
    out = {}
    for it in sorted(items, key=lambda x: str(x.get("voiced_at") or "")):
        rv = (reviews or {}).get(it.get("id"))
        if it.get("upload") or it.get("stage") not in ("final_review", "approved"):
            continue
        post = (it.get("qc") or {}).get("post") or {}
        if not (post.get("pass") and (post.get("score") or 0) >= 75 and post.get("critical") == 0):
            continue
        p = RG.script_path(it)
        if not os.path.exists(p) or it.get("voiced_sha") != AD.sha(p):
            continue
        if RG.approval(it, rv, it.get("voiced_at")):
            continue
        out.setdefault((RG.channel(it), it.get("kind") or "long"), []).append(it)   # a Short ("en.v3") fills the "en" channel's Short slots
    return out


def taken_days(items, lang, kind):
    """{local date: n} of posts of this channel and kind already on GrabCast/YouTube (they use up that day's slots)."""
    off = CFG["channels"][lang]["utc_offset"]
    tz = datetime.timezone(datetime.timedelta(hours=int(off[:3]), minutes=int(off[0] + off[4:6])))
    out = {}
    for it in items or []:
        up = it.get("upload") or {}
        at = RG.ts(up.get("publish_at"))
        if up and up.get("state") != "deferred" and at and RG.channel(it) == lang and (it.get("kind") or "long") == kind:
            d = at.astimezone(tz).date().isoformat()
            out[d] = out.get(d, 0) + 1
    return out


def build(start, days, stock, items=None):
    channels = list(CFG["channels"])
    g = CFG["grabcast"]
    turns = own_turns(channels, days, CFG["api_uploads_per_day"])
    gap, taken, slots = CFG["min_gap_minutes"], [], []
    for n in range(days):
        day = start + datetime.timedelta(days=n)
        for lang in channels:
            off = CFG["channels"][lang]["utc_offset"]
            own_short_left = turns.get((n, lang)) == "short"
            for kind, k, local in [("long", 0, CFG["long_local"])] + [("short", i + 1, t) for i, t in enumerate(CFG["short_local"])]:
                want = datetime.datetime.fromisoformat(f"{day.isoformat()}T{local}:00{off}")
                yt = free_time(want, taken, gap)
                fb = free_time(yt + datetime.timedelta(minutes=CFG["fb_offset_minutes"]), taken, gap)
                own = (kind == "long" and turns.get((n, lang)) == "long") or (kind == "short" and own_short_left)
                if kind == "short":
                    own_short_left = False
                slots.append({"date": day.isoformat(), "channel": lang, "kind": kind, "n": k, "id": None, "status": "empty",
                              "publish_at": yt.astimezone(want.tzinfo).isoformat(), "fb_publish_at": fb.astimezone(want.tzinfo).isoformat(),
                              "route": "grabcast", "own_api_turn": own})
    by_time = sorted(slots, key=lambda s: datetime.datetime.fromisoformat(s["publish_at"]))
    placed = items
    for (lang, kind), items in stock.items():
        # ramp with the stock: never empty it in one burst; spread over at least buffer_days
        per_day = min(g["max_longs"] if kind == "long" else g["max_shorts"], max(1, math.ceil(len(items) / CFG["buffer_days_min"])))
        queue, used = list(items), taken_days(placed, lang, kind)
        for s in by_time:
            if queue and s["channel"] == lang and s["kind"] == kind and used.get(s["date"], 0) < per_day:
                s["id"], s["status"] = queue.pop(0)["id"], "approved"
                used[s["date"]] = used.get(s["date"], 0) + 1
    per_date = {}
    for s in by_time:                                      # hard total cap
        if s["id"]:
            per_date[s["date"]] = per_date.get(s["date"], 0) + 1
            if per_date[s["date"]] > g["total_per_day"]:
                s["id"], s["status"] = None, "empty"
    ids = [s["id"] for s in slots if s["id"]]
    assert len(ids) == len(set(ids)), "a video is scheduled twice"
    return by_time


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--start"); ap.add_argument("--days", type=int, default=CFG["buffer_days_max"])
    ap.add_argument("--reviews", help="JSON file instead of Firestore; without either, the stage in videos.json counts")
    ap.add_argument("--out", default=os.path.join(AD.ROOT, "pipeline/data/schedule/plan.json"))
    a = ap.parse_args(argv)
    start = datetime.date.fromisoformat(a.start) if a.start else datetime.datetime.now(datetime.timezone.utc).date() + datetime.timedelta(days=1)
    items = AD.load()["items"]
    reviews = RG.fetch_reviews(a.reviews)
    if reviews is None:   # no Firestore access: only what the queue file itself marks approved
        reviews = {i["id"]: {"stage": "approved", "at": i.get("updated")} for i in items if i.get("stage") == "approved"}
    stock = approved_stock(items, reviews)
    slots = build(start, a.days, stock, items)
    channels = list(CFG["channels"])
    inventory = {}
    for c in channels:
        mine = [i for i in items if RG.channel(i) == c and not i.get("upload")]
        inventory[c] = {"approved_long": len(stock.get((c, "long"), [])), "approved_short": len(stock.get((c, "short"), [])),
                        "waiting_owner": sum(1 for i in mine if i.get("stage") in ("draft_silent", "final_review")),
                        "days_of_long": len(stock.get((c, "long"), [])), "days_of_short": len(stock.get((c, "short"), [])) // CFG["grabcast"]["max_shorts"]}
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump({"dry_run": True, "generated": AD.now(), "start": start.isoformat(), "days": a.days,
                   "ceiling_per_day": CFG["grabcast"]["total_per_day"], "inventory": inventory, "slots": slots}, f, ensure_ascii=False, indent=1); f.write("\n")
    print(f"{len(slots)} slots, {sum(1 for s in slots if s['id'])} filled with approved videos -> {a.out}")
    for c, v in inventory.items():
        print(f"  {c}: {v}")


if __name__ == "__main__":
    main()
