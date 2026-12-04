#!/usr/bin/env python3
"""Approved videos -> YouTube through GrabCast, per pipeline/data/schedule/plan.json. DRY-RUN unless --send AND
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


def cfg():
    return json.load(open(os.path.join(AD.ROOT, "config/publish_schedule.json"), encoding="utf-8"))["grabcast"]


def enabled(c):
    return c.get("enabled") is True and bool(c.get("owner_ok"))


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


def over_cap(items, it, at, c):
    """"" or why posting `it` at `at` would break a cap."""
    near = [x for x in items if busy(x) and x["id"] != it["id"] and RG.ts((x.get("upload") or {}).get("publish_at"))
            and abs(RG.ts(x["upload"]["publish_at"]) - at) < 24 * H]
    if len(near) >= c["total_per_day"]:
        return "total cap %d/24h" % c["total_per_day"]
    same = [x for x in near if x.get("lang") == it.get("lang")]
    if len(same) >= c["per_account_youtube"]:
        return "account cap %d/24h" % c["per_account_youtube"]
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


def post_one(it, slot, account, meta, video):
    key = hashlib.sha1(("av|" + it["id"] + "|" + it["voiced_sha"]).encode()).hexdigest()[:32]   # fixed per (clip, channel)
    media = GP.upload(video, "long", 0, "up-" + key, "video/mp4")
    body = {"title": meta["title"][:100], "caption": meta["description"][:4900], "media_ids": [media], "timezone": "UTC",
            "targets": [{"account_id": account, "kind": "video", "options": {"privacy_status": "public", "made_for_kids": False,
                                                                              "contains_synthetic_media": True, "category_id": "27"}}]}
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
        at = RG.ts(slot["publish_at"]).strftime("%Y-%m-%dT%H:%M:%SZ")
        print("%s %s -> GrabCast YouTube %s at %s" % ("SEND" if send else "DRY-RUN", cid, it["lang"], at))
        if not send:
            continue
        account = os.environ.get("GRABCAST_ACC_YT_" + GP.key_of(it["lang"]))
        if not account or not os.environ.get("GRABCAST_API_KEY"):
            print("skip %s: GrabCast secrets not set" % cid)
            continue
        d = tempfile.mkdtemp()
        if RG.gh("run", "download", str(it["run_id"]), "-n", "long-%s-%s" % (it["slug"], it["lang"]), "-D", d).returncode:
            print("::warning::%s: render artifact is gone (14 days): voice it again" % cid)
            continue
        meta = RG.release_meta(it, slot, os.path.join(d, cid + ".words.json"))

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
            result = {"state": "scheduled", "post_id": post_one(it, at, account, meta, os.path.join(d, cid + ".mp4"))}
        except Defer as e:
            result = {"state": "deferred", "retry_after": (RG.utcnow() + 24 * H).strftime("%Y-%m-%dT%H:%M:%SZ"), "why": str(e)}
        except Stop as e:
            result = {"state": "deferred", "retry_after": (RG.utcnow() + 12 * H).strftime("%Y-%m-%dT%H:%M:%SZ"), "why": str(e)}
            stop = True
        except (Exception, SystemExit) as e:
            failed = 1
            print("::error::%s: %s" % (cid, str(e)[:200]))

        def done(x, result=result):
            x["upload"].update(result)
            return True
        RG.update_item(cid, done, "grabcast: %s %s" % (cid, result["state"]), a.push)
        print(cid, result["state"])
        if stop:
            break
    return failed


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
        up = it.get("upload") or {}
        if up.get("via") != "grabcast" or up.get("state") not in ("scheduled", "overdue"):
            continue
        if not a.send:
            print("would check %s (post %s, planned %s)" % (it["id"], up.get("post_id"), up.get("publish_at")))
            continue
        st, d = GP.gc("GET", "posts/%s" % up["post_id"])
        pid = published_id(d.get("post") or d) if st < 400 else ""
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
