#!/usr/bin/env python3
"""DRY-RUN publishing calendar for all channels. No network, no upload, no TTS.

  python3 scripts/schedule_plan.py --start 2026-12-07 --days 18 [--shorts 3] [--out pipeline/data/schedule/plan.json]

Target per channel and per Facebook Page: 1 long + 2-3 Shorts a day, at local market times. The YouTube API allows
api_uploads_per_day (longs AND Shorts) for ALL channels together, so API turns rotate evenly (owner: split equally):
each channel gets the same number of turns per cycle, alternating long / Short. route=api: publish-approved may upload;
route=studio_manual: the owner schedules it by hand. A channel without a script passing PRE (>= 92) skips its turn.
Lock: no two publish times (YouTube or Facebook, any channel) closer than min_gap_minutes; a script is used once.
"""
import argparse, datetime, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_draft as AD

CFG = json.load(open(os.path.join(AD.ROOT, "config/publish_schedule.json"), encoding="utf-8"))
UTC = datetime.timezone.utc


def inventory():
    """{(lang, kind): [(slug, id)]} of scripts passing PRE."""
    inv = {}
    for cid, kind, slug, suffix, path in AD.candidates():
        q = AD.pre(path)
        if q and q["pass"]:
            inv.setdefault((suffix.split(".")[0], kind), []).append((slug, cid))
    return inv


def api_turns(channels, days, per_day):
    """{(day_index, channel): "long" | "short"}: round robin; each channel alternates long, Short, long, ..."""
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


def build(start, days, shorts, inv, stage):
    channels = list(CFG["channels"])
    turns = api_turns(channels, days, CFG["api_uploads_per_day"])
    gap, taken, slots = CFG["min_gap_minutes"], [], []
    for n in range(days):
        day = start + datetime.timedelta(days=n)
        for lang in channels:
            off = CFG["channels"][lang]["utc_offset"]
            hm = [("long", 0, CFG["long_local"])] + [("short", k + 1, CFG["short_local"][k]) for k in range(shorts)]
            turn = turns.get((n, lang))
            first_short = True
            for kind, k, local in hm:
                want = datetime.datetime.fromisoformat(f"{day.isoformat()}T{local}:00{off}")
                yt = free_time(want, taken, gap)
                fb = free_time(yt + datetime.timedelta(minutes=CFG["fb_offset_minutes"]), taken, gap)
                api = turn == kind and (kind == "long" or first_short)
                first_short = first_short and kind != "short"
                slots.append({"date": day.isoformat(), "channel": lang, "kind": kind, "n": k, "id": None,
                              "publish_at": yt.astimezone(want.tzinfo).isoformat(),
                              "fb_publish_at": fb.astimezone(want.tzinfo).isoformat(),
                              "route": "api" if api else "studio_manual"})
    # scripts: API turns take them first (date order), then manual slots; each script once; Shorts need their long first
    by_time = sorted(slots, key=lambda s: datetime.datetime.fromisoformat(s["publish_at"]))
    for lang in channels:
        longs = sorted(inv.get((lang, "long"), []), key=lambda x: (x[0] not in dict(inv.get((lang, "short"), [])), x[0]))
        shorts_ = dict(inv.get((lang, "short"), []))
        mine = [s for s in by_time if s["channel"] == lang]
        order = [s for s in mine if s["route"] == "api"] + [s for s in mine if s["route"] != "api"]
        placed = {}                                       # slug -> publish time of its long
        for s in order:
            at = datetime.datetime.fromisoformat(s["publish_at"])
            if s["kind"] == "long" and longs:
                slug, s["id"] = longs.pop(0)
                placed[slug] = at
            elif s["kind"] == "short":
                slug = next((x for x, t in placed.items() if t < at and x in shorts_), None)
                if slug:
                    s["id"], s["long_ref"] = shorts_.pop(slug), slug + "." + lang
    for s in slots:
        s["status"] = "needs_script" if not s["id"] else ("review:" + stage[s["id"]] if s["id"] in stage else "needs_draft")
        if not s["id"]:
            s["route"] = None if s["route"] != "api" else "api_skipped"
    ids = [s["id"] for s in slots if s["id"]]
    assert len(ids) == len(set(ids)), "a script is scheduled twice"
    slots.sort(key=lambda s: datetime.datetime.fromisoformat(s["publish_at"]))
    return slots, turns


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", required=True); ap.add_argument("--days", type=int, default=18)
    ap.add_argument("--shorts", type=int, default=CFG["shorts_per_day"], choices=(2, 3))
    ap.add_argument("--out", default=os.path.join(AD.ROOT, "pipeline/data/schedule/plan.json"))
    a = ap.parse_args()
    start = datetime.date.fromisoformat(a.start)
    stage = {i.get("id"): i.get("stage") for i in AD.load()["items"]}
    inv = inventory()
    slots, turns = build(start, a.days, a.shorts, inv, stage)
    chans = list(CFG["channels"])
    cap = CFG["api_uploads_per_day"]
    per_week = {c: {k: round(sum(1 for (n, x), v in turns.items() if x == c and v == k) * 7 / a.days, 1) for k in ("long", "short")} for c in chans}
    runway = {c: {"long": len(inv.get((c, "long"), [])), "short": len(inv.get((c, "short"), []))} for c in chans}
    demand = {"uploads_per_day": len(chans) * (1 + a.shorts), "api_cap_per_day": cap, "manual_per_day": len(chans) * (1 + a.shorts) - cap}
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump({"dry_run": True, "generated": AD.now(), "start": a.start, "days": a.days, "shorts_per_day": a.shorts,
                   "demand": demand, "api_turns_per_week": per_week, "scripts_ready": runway, "slots": slots}, f, ensure_ascii=False, indent=1); f.write("\n")
    print(f"{len(slots)} slots, {sum(1 for s in slots if s['id'])} with a script -> {a.out}\ndemand: {demand}")
    for c in chans:
        print(f"  {c}: API/week {per_week[c]}  scripts {runway[c]}")


if __name__ == "__main__":
    main()
