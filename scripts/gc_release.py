#!/usr/bin/env python3
"""Approved videos (longs AND Shorts) -> YouTube (+ the language's Facebook Page when grabcast.facebook) through GrabCast, per pipeline/data/schedule/plan.json. DRY-RUN unless --send AND
config/publish_schedule.json grabcast.enabled + owner_ok. A "scheduled" answer is never trusted: `reconcile` only marks a
video uploaded when GrabCast reports it published WITH a platform post id.

  gc_release.py schedule  [--send] [--push] [--reviews FILE]
  gc_release.py reconcile [--send] [--push]
422 rate_cap -> deferred 24 h (never worked around); 503 db_budget_guard -> stop the whole run.
"""
import argparse, datetime, glob, hashlib, json, os, re, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_draft as AD
import release_gate as RG
import grabcast_post as GP

H = datetime.timedelta(hours=1)


class Defer(Exception):
    pass


class Stop(Exception):
    pass


SCHED = json.load(open(os.path.join(AD.ROOT, "config/publish_schedule.json"), encoding="utf-8"))


def cfg():
    return SCHED["grabcast"]


def enabled(c):
    return c.get("enabled") is True and bool(c.get("owner_ok"))


def facebook_on(c):
    """Page copies through GrabCast: needs facebook=true AND a dated owner record (config/upload.json is the separate Graph API path)."""
    return c.get("facebook") is True and bool(re.match(r"20\d\d-\d\d-\d\d ", str(c.get("facebook_owner_ok") or "")))


HOST_GONE = "GrabCast API host answers HTML 404 on every path (Cloud Run service gone?): check GRABCAST_API_BASE"


def host_gone(text):
    """A 404 whose body is an HTML page, not the API's JSON: the base URL serves no GrabCast API at all (seen 2026-12-12)."""
    return "404" in text and "<html" in text.lower()


def check_response(st, d, step):
    code = GP.err(st, d) + " " + json.dumps(d)[:200]
    if st == 422 and "rate_cap" in code:
        raise Defer(step + ": rate_cap")
    if st == 503 and "db_budget_guard" in code:
        raise Stop(step + ": db_budget_guard")
    if st >= 400:
        raise RuntimeError(step + ": " + GP.err(st, d))


def busy(it):
    """Counts against the caps: anything that is or may be on GrabCast/YouTube."""
    up = it.get("upload")
    return bool(up) and up.get("state") != "deferred"


def fb_busy(it):
    fb = it.get("facebook")
    return bool(fb) and fb.get("via") == "grabcast" and fb.get("state") not in ("deferred", "skipped")


def kind(it):
    return it.get("kind") or "long"


def artifact_name(it):
    """render-long.yml keeps long-<slug>-<lang>; render.yml keeps every language of a Short in videos-<slug> (14 days)."""
    return "videos-%s" % it["slug"] if kind(it) == "short" else "long-%s-%s" % (it["slug"], it["lang"])


def local_day(it, at):
    off = ((SCHED.get("channels") or {}).get(RG.channel(it)) or {}).get("utc_offset", "+00:00")
    sign, hh, mm = (-1 if off.startswith("-") else 1), int(off[1:3]), int(off[4:6])
    return (at + sign * datetime.timedelta(hours=hh, minutes=mm)).date()


def over_cap(items, it, at, c):
    """"" or why posting `it` at `at` would break a cap."""
    near = [x for x in items if busy(x) and x["id"] != it["id"] and RG.ts((x.get("upload") or {}).get("publish_at"))
            and abs(RG.ts(x["upload"]["publish_at"]) - at) < 24 * H]
    # GrabCast counts every post: the Page copies scheduled through it share the same daily total
    fb_near = [x for x in items if fb_busy(x) and x["id"] != it["id"] and RG.ts(x["facebook"].get("publish_at"))
               and abs(RG.ts(x["facebook"]["publish_at"]) - at) < 24 * H]
    extra = 2 if facebook_on(c) else 1          # this clip, and its Page copy when Facebook is on
    if len(near) + len(fb_near) + extra > c["total_per_day"]:
        return "total cap %d/24h" % c["total_per_day"]
    waiting = [x for x in items if busy(x) and x["id"] != it["id"] and (RG.ts((x.get("upload") or {}).get("publish_at")) or at) > datetime.datetime.now(datetime.timezone.utc)]
    if len(waiting) >= c.get("max_pending", 300):         # GrabCast keeps at most 300 waiting posts per owner
        return "pending cap %d" % c.get("max_pending", 300)
    same = [x for x in near if RG.channel(x) == RG.channel(it)]   # a Short ("en.v3") posts to the same channel as the long ("en")
    if len(same) >= c["per_account_youtube"]:
        return "account cap %d/24h" % c["per_account_youtube"]
    # long/Short turns count the channel's LOCAL calendar day, like the plan (1 long + 3 Shorts a day): a rolling window would let
    # yesterday's slot, moved 10 min later by the gap rule, block today's
    day = local_day(it, at)
    today = [x for x in items if busy(x) and x["id"] != it["id"] and RG.channel(x) == RG.channel(it)
             and RG.ts(x["upload"].get("publish_at")) and local_day(x, RG.ts(x["upload"]["publish_at"])) == day]
    cap = c["max_shorts"] if kind(it) == "short" else c["max_longs"]
    if sum(1 for x in today if kind(x) == kind(it)) >= cap:
        return "%s cap %d/day on this channel" % (kind(it), cap)
    if any(abs(RG.ts(x["upload"]["publish_at"]) - at) < c["min_hours_same_channel"] * H for x in same):
        return "closer than %d h to another post of this channel" % c["min_hours_same_channel"]
    return ""


def retryable(it, now):
    up = it.get("upload") or {}
    return up.get("state") == "deferred" and RG.ts(up.get("retry_after")) and now >= RG.ts(up["retry_after"])


def due(items, reviews, plan, now, c):
    out = []
    for s in plan.get("slots", []):
        at = RG.ts(s.get("publish_at"))
        it = next((x for x in items if s.get("id") and x.get("id") == s["id"]), None)
        if it and s.get("kind") and s["kind"] != kind(it):
            print("skip %s: plan slot is a %s, the video a %s" % (it["id"], s["kind"], kind(it)))
            continue
        if not it or not at or not (now + datetime.timedelta(minutes=30) <= at <= now + datetime.timedelta(hours=c["schedule_ahead_hours"])):
            continue
        probe = dict(it)
        if retryable(it, now):
            probe.pop("upload")
        # upload_check owns the approval rules; the slot test there is for the own-project path, so give it this slot
        why = RG.upload_check(probe, reviews.get(it["id"]), {"slots": [dict(s, kind="long", own_api_turn=True)]}, now) or over_cap(items, it, at, c)
        if why:
            print("skip %s: %s" % (it["id"], why))
        else:
            out.append((s, dict(it)))
    return out


def post_one(it, slot, account, meta, video, platform="youtube"):
    fb = platform == "facebook"
    short = kind(it) == "short"
    key = hashlib.sha1((("av-fb|" if fb else "av|") + it["id"] + "|" + it["voiced_sha"]).encode()).hexdigest()[:32]   # fixed per (clip, channel)
    try:
        # the key is salted by the hour: a stored failure (404 on media/upload-url) must not be replayed for the same key on every retry
        media = GP.upload(video, "short" if short else "long", 0, "up-" + hashlib.sha1((key + RG.utcnow().strftime("%Y%m%d%H")).encode()).hexdigest()[:32], "video/mp4")
    except (Exception, SystemExit) as e:   # nothing exists at GrabCast before the post is created, and the keys are fixed: safe to retry later
        if host_gone(str(e)):   # every clip would fail the same way: stop the batch instead of re-slotting each one
            raise Stop("upload failed before any post existed: " + HOST_GONE)
        raise Defer("upload failed before any post existed: %s" % str(e)[:120])
    # a Page post cannot carry the YouTube link yet (unknown at scheduling time): drop that placeholder line
    caption = "\n".join(x for x in meta["fb_caption"].split("\n") if not x.startswith("▶ YouTube:")) if fb else meta["description"]
    # NOTE: this always posts public. Use it only on the owner-approved public branch; never dispatch it for private tests.
    options = {} if fb else {"privacy_status": "public", "made_for_kids": False, "contains_synthetic_media": True, "category_id": "27"}
    body = {"title": meta["title"][:100], "caption": caption[:4900], "media_ids": [media], "timezone": "UTC",
            "targets": [{"account_id": account, "kind": ("reel" if fb else "short") if short else "video", "options": options}]}
    st, d = GP.gc("POST", "posts", body, idem="post-" + key)
    check_response(st, d, "create")
    pid = str(((d.get("post") or d)).get("id") or "")
    if not pid:
        raise RuntimeError("create: no post id")
    st, d = GP.gc("POST", "validate", {"post_id": pid, "scheduled_at": slot})
    if st != 403:
        check_response(st, d, "validate")
    st, d = GP.gc("POST", "posts/%s/schedule" % pid, {"scheduled_at": slot, "consent": True}, idem="sched-" + key)
    check_response(st, d, "schedule")
    return pid


def cmd_schedule(a, reviews, c):
    send = a.send and enabled(c)
    if a.send and not send:
        print("GrabCast publishing is OFF (config/publish_schedule.json): dry-run only")
    plan = json.load(open(RG.PLAN, encoding="utf-8"))
    now, failed = RG.utcnow(), 0
    for slot, it in due(AD.load()["items"], reviews, plan, now, c):
        cid = it["id"]
        at = RG.ts(slot["publish_at"]).astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        print("%s %s %s -> GrabCast YouTube %s at %s%s" % ("SEND" if send else "DRY-RUN", kind(it), cid, RG.channel(it), at,
                                                          " + Facebook Page" if facebook_on(c) else ""))
        if not send:
            continue
        account = os.environ.get("GRABCAST_ACC_YT_" + GP.key_of(RG.channel(it)))
        if not account or not os.environ.get("GRABCAST_API_KEY"):
            print("skip %s: GrabCast secrets not set" % cid)
            continue
        d = tempfile.mkdtemp()
        if RG.gh("run", "download", str(it["run_id"]), "-n", artifact_name(it), "-D", d).returncode:
            print("::warning::%s: render artifact %s is gone (14 days): voice it again" % (cid, artifact_name(it)))
            continue
        video = next(iter(glob.glob(os.path.join(d, "**", cid + ".mp4"), recursive=True)), "")
        if not video:
            print("::warning::%s: %s.mp4 is not in artifact %s" % (cid, cid, artifact_name(it)))
            continue
        meta = RG.release_meta(it, slot, os.path.join(d, cid + ".words.json"), RG.human_approved(it, reviews.get(cid)))

        def claim(x, slot=slot, at=at):   # the lock, pushed before any GrabCast call
            if x.get("upload") and not retryable(x, RG.utcnow()):
                return False
            if over_cap(AD.load()["items"], x, RG.ts(at), c):
                return False
            x["upload"] = {"state": "uploading", "via": "grabcast", "at": AD.now(), "publish_at": at, "fb_publish_at": slot.get("fb_publish_at")}
            return True
        if not RG.update_item(cid, claim, "grabcast: claim " + cid, a.push):
            continue
        result = {"state": "check_grabcast"}      # unknown outcome: a person looks, never an automatic retry
        stop = False
        try:
            result = {"state": "scheduled", "post_id": post_one(it, at, account, meta, video)}
        except Defer as e:
            result = {"state": "deferred", "retry_after": (RG.utcnow() + 24 * H).strftime("%Y-%m-%dT%H:%M:%SZ"), "why": str(e)}
        except Stop as e:
            result = {"state": "deferred", "retry_after": (RG.utcnow() + 12 * H).strftime("%Y-%m-%dT%H:%M:%SZ"), "why": str(e)}
            stop = True
            if HOST_GONE in str(e):
                failed = 1
                print("::error::" + HOST_GONE)
        except (Exception, SystemExit) as e:
            failed = 1
            print("::error::%s: %s" % (cid, str(e)[:200]))

        def done(x, result=result):
            if result.get("state") == "deferred" and result.get("why", "").startswith("upload failed"):
                x.pop("upload", None)    # no post exists: drop the lock so the planner gives the clip a new slot (it skips clips that carry `upload`)
            else:
                x["upload"].update(result)
            return True
        RG.update_item(cid, done, "grabcast: %s %s" % (cid, result["state"]), a.push)
        print(cid, result["state"], result.get("why", ""))
        if result["state"] == "scheduled" and facebook_on(c):
            failed |= facebook_post(a, it, slot, meta, video)
        if stop:
            break
    return failed


def facebook_post(a, it, slot, meta, video):
    """The same approved video to the language's Page through GrabCast (config grabcast.facebook, default false). item.facebook
    is the same lock the direct Graph API path uses, so a Page never gets a video twice."""
    cid = it["id"]
    account = os.environ.get("GRABCAST_ACC_FB_" + GP.key_of(RG.channel(it)))
    when = RG.ts(slot.get("fb_publish_at"))
    if not account or not when:
        print("skip Facebook %s: no Page connected in GrabCast or no time in the plan" % cid)
        return 0
    if not page_connected(account):     # the secret must name a Facebook Page that is connected in the GrabCast workspace
        print("::warning::skip Facebook %s: GRABCAST_ACC_FB_%s is not a connected Facebook Page in GrabCast" % (cid, GP.key_of(RG.channel(it))))
        return 0
    at = when.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    def claim(x):
        if x.get("facebook"):
            return False
        x["facebook"] = {"state": "posting", "via": "grabcast", "at": AD.now(), "publish_at": at}
        return True
    if not RG.update_item(cid, claim, "grabcast: claim facebook " + cid, a.push):
        return 0
    result, failed = {"state": "check_page"}, 0
    try:
        result = {"state": "scheduled", "post_id": post_one(it, at, account, meta, video, "facebook")}
    except (Exception, SystemExit) as e:
        failed = 1
        print("::error::%s (Facebook): %s" % (cid, str(e)[:200]))

    def done(x):
        x["facebook"].update(result)
        return True
    RG.update_item(cid, done, "grabcast: facebook %s %s" % (cid, result["state"]), a.push)
    return failed


_PAGES = None


def page_connected(account):
    """True only when GrabCast lists `account` as a Facebook Page of this workspace (read once per run; unreadable = not connected)."""
    global _PAGES
    if _PAGES is None:
        try:
            _PAGES = {str(x.get("id")) for x in GP.accounts() if GP.plat(x) == "facebook_page"
                      and str(x.get("status") or "").lower() not in ("disconnected", "expired", "revoked", "error", "inactive", "needs_reauth")}
        except (Exception, SystemExit) as e:
            print("::warning::GrabCast accounts unreadable, Facebook skipped: %s" % str(e)[:160])
            _PAGES = set()
    return str(account) in _PAGES


def reconcile_facebook(a, it, now):
    fb = it.get("facebook") or {}
    if fb.get("via") != "grabcast" or fb.get("state") not in ("scheduled", "overdue"):
        return 0
    if not a.send:
        print("would check Facebook %s (post %s)" % (it["id"], fb.get("post_id")))
        return 0
    st, d = GP.gc("GET", "posts/%s" % fb["post_id"])
    if st >= 400:   # the post could not be read (API down / host gone): unknown, not "not published"; keep the state
        print("::warning::%s: Facebook post %s unreadable (HTTP %s): state kept" % (it["id"], fb["post_id"], st))
        return 0
    pid = published_id(d.get("post") or d)
    late = RG.ts(fb.get("publish_at")) and now > RG.ts(fb["publish_at"]) + 2 * H
    if not pid and not late:
        return 0
    change = {"state": "published", "video_id": pid} if pid else {"state": "overdue"}
    if not pid:
        print("::error::%s: Facebook not published 2 h after its time: check GrabCast" % it["id"])

    def done(x):
        x["facebook"].update(change)
        return True
    RG.update_item(it["id"], done, "grabcast: facebook %s %s" % (it["id"], change["state"]), a.push)
    return 0 if pid else 1


def published_id(post):
    """Platform post id, only if GrabCast says the target is published. Response shape not verified against the live API."""
    for t in (post.get("targets") or [post]):
        status = str(t.get("status") or post.get("status") or "").lower()
        pid = t.get("platform_post_id") or t.get("external_post_id") or t.get("external_id")
        if status == "published" and pid:
            return str(pid)
    return ""


def cmd_reconcile(a, reviews, c):
    now, failed = RG.utcnow(), 0
    for it in [dict(x) for x in AD.load()["items"]]:
        failed |= reconcile_facebook(a, it, now)
        up = it.get("upload") or {}
        if up.get("via") != "grabcast" or up.get("state") not in ("scheduled", "overdue"):
            continue
        if not a.send:
            print("would check %s (post %s, planned %s)" % (it["id"], up.get("post_id"), up.get("publish_at")))
            continue
        st, d = GP.gc("GET", "posts/%s" % up["post_id"])
        if st >= 400:   # unreadable (API down / host gone) is unknown, not "not published": never mark overdue on it
            print("::warning::%s: post %s unreadable (HTTP %s): state kept" % (it["id"], up["post_id"], st))
            failed = 1
            continue
        pid = published_id(d.get("post") or d)
        late = RG.ts(up.get("publish_at")) and now > RG.ts(up["publish_at"]) + 2 * H
        if pid:
            change = {"state": "uploaded", "yt_id": pid}
        elif late:
            change, failed = {"state": "overdue"}, 1
            print("::error::%s: not published 2 h after its time: check GrabCast / upload in Studio" % it["id"])
        else:
            continue

        def done(x, change=change):
            x["upload"].update(change)
            return True
        RG.update_item(it["id"], done, "grabcast: %s %s" % (it["id"], change["state"]), a.push)
    return failed


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("schedule", "reconcile"))
    ap.add_argument("--send", action="store_true"); ap.add_argument("--push", action="store_true"); ap.add_argument("--reviews")
    a = ap.parse_args(argv)
    c = cfg()
    if a.cmd == "reconcile":   # read-only on GrabCast
        return cmd_reconcile(a, {}, c)
    reviews = RG.fetch_reviews(a.reviews)
    if reviews is None:
        print("::notice::REVIEW_FIREBASE_SA is not set: owner decisions cannot be read, nothing to do")
        return 0
    return cmd_schedule(a, reviews, c)


if __name__ == "__main__":
    sys.exit(main())
