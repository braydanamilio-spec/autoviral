#!/usr/bin/env python3
"""DRY-RUN publishing calendar: 1 long + 1-2 Shorts per channel per day. No network, no upload, no TTS.

  python3 scripts/schedule_plan.py --start 2026-12-07 --days 14 [--shorts 2] [--out pipeline/data/schedule/plan.json]

A slot is filled only by a script that passes the PRE gate (>= 92, no critical). A Short is paired with the long of the
same slug and language, goes out later the same day and links back to it. Uploads: the YouTube API takes the longs
first (<= api_uploads_per_day, one Google project); everything else is listed for manual upload in Studio.
"""
import argparse, datetime, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_draft as AD

CFG = json.load(open(os.path.join(AD.ROOT, "config/publish_schedule.json"), encoding="utf-8"))


def inventory():
    """{(lang, kind): [(slug, id)]} of scripts passing PRE."""
    inv = {}
    for cid, kind, slug, suffix, path in AD.candidates():
        q = AD.pre(path)
        if q and q["pass"]:
            inv.setdefault((suffix.split(".")[0], kind), []).append((slug, cid))
    # shorts of other languages / versions (render/<slug>.<lang>.v3.json) are picked up once they exist and pass
    return inv


def at(day, hhmm, offset):
    return f"{day.isoformat()}T{hhmm}:00{offset}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", required=True); ap.add_argument("--days", type=int, default=14)
    ap.add_argument("--shorts", type=int, default=CFG["shorts_per_day"], choices=(1, 2))
    ap.add_argument("--out", default=os.path.join(AD.ROOT, "pipeline/data/schedule/plan.json"))
    a = ap.parse_args()
    start = datetime.date.fromisoformat(a.start)
    stage = {i.get("id"): i.get("stage") for i in AD.load()["items"]}
    inv = inventory()
    slots, runway = [], {}
    for lang, ch in CFG["channels"].items():
        longs = sorted(inv.get((lang, "long"), [])); shorts = dict(inv.get((lang, "short"), []))
        with_short = sorted(longs, key=lambda x: (x[0] not in shorts, x[0]))   # pairs first
        runway[lang] = {"long_days": len(longs), "short_days_at_1": len(shorts), "short_days_at_2": len(shorts) // 2}
        spare = [s for s in sorted(shorts) if s not in dict(longs)]
        if spare:
            runway[lang]["shorts_without_long"] = spare
        for n in range(a.days):
            day = start + datetime.timedelta(days=n)
            slug, long_id = with_short[n] if n < len(with_short) else (None, None)
            slots.append({"date": day.isoformat(), "channel": lang, "kind": "long", "id": long_id,
                          "publish_at": at(day, CFG["long_local"], ch["utc_offset"]),
                          "status": "needs_script" if not long_id else ("review:" + stage[long_id] if long_id in stage else "needs_draft")})
            for k in range(a.shorts):
                # one written Short per long today; a second one needs its own script derived from the same long
                sid = shorts.get(slug) if k == 0 and slug else None
                slots.append({"date": day.isoformat(), "channel": lang, "kind": "short", "id": sid, "long_ref": long_id,
                              "publish_at": at(day, CFG["short_local"][k], ch["utc_offset"]),
                              "link_back": "add the long's URL to the description once it has a video id" if long_id else None,
                              "status": "needs_script" if not sid else ("review:" + stage[sid] if sid in stage else "needs_draft")})
    # route: per publish day, longs first (earliest first) take the API slots; the rest is manual
    used = {}
    for s in sorted(slots, key=lambda x: (x["date"], x["kind"] != "long", datetime.datetime.fromisoformat(x["publish_at"]))):
        if s["id"] is None:
            s["route"] = None; continue
        n = used.get(s["date"], 0)
        s["route"] = "api" if n < CFG["api_uploads_per_day"] else "studio_manual"
        used[s["date"]] = n + 1
    slots.sort(key=lambda x: datetime.datetime.fromisoformat(x["publish_at"]))
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump({"dry_run": True, "generated": AD.now(), "start": a.start, "days": a.days, "shorts_per_day": a.shorts,
                   "runway": runway, "slots": slots}, f, ensure_ascii=False, indent=1); f.write("\n")
    u = CFG["units"]; cap = CFG["api_uploads_per_day"]
    print(f"{len(slots)} slots, {sum(1 for s in slots if s['id'])} with a script -> {a.out}")
    print(f"demand/day: {len(CFG['channels']) * (1 + a.shorts)} videos; API cap {cap} = {cap * u['upload']} units + thumbnails {cap * u['thumbnail']}; "
          f"captions fit for {max(0, (CFG['api_units_per_day'] - cap * (u['upload'] + u['thumbnail'])) // u['captions'])} of {cap}")
    for lang, r in runway.items():
        print(f"  {lang}: {r}")


if __name__ == "__main__":
    main()
