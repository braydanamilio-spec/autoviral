#!/usr/bin/env python3
"""Publishing WITHOUT a human review, fail-closed (docs/AUTO-PUBLISH.md). OFF by default (config/auto_publish.json).
An item may skip the owner approval only if every check below is positively proven; anything missing or unreadable blocks it.
  python3 scripts/auto_gate.py report        # why each queued item is (not) eligible; changes nothing"""
import datetime, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_draft as AD

CFG = os.path.join(AD.ROOT, "config/auto_publish.json")
# QC POST criteria measured on the real mp4 -> lowest accepted share of the criterion's points (the total must still be >= 92)
MIN_SHARE = {"technical": .9, "loudness": .9, "silence": .9, "voice_asr": .9, "sync": .9,      # audio + karaoke
             "layout": .9, "frames": .9, "visual": .85, "thumbnail": .9}                        # real frames + thumbnail
VETO_FREE = (None, "draft_silent", "visual_approved", "final_review", "approved")


def config(path=None):
    try:
        c = json.load(open(path or CFG, encoding="utf-8"))
        return c if isinstance(c, dict) else {"stop": True}
    except (OSError, ValueError):
        return {"stop": True}      # unreadable: nothing goes out


def stopped(c=None):
    """Emergency stop: anything but an explicit false stops every upload, owner-approved ones too."""
    return (config() if c is None else c).get("stop") is not False


def enabled(c=None):
    c = config() if c is None else c
    return not stopped(c) and c.get("enabled") is True and bool(c.get("owner_ok")) and bool(c.get("private_test_ok"))


def script_path(it):
    return os.path.join(AD.ROOT, "render" if it.get("kind") == "short" else "render/long", "%s.json" % it.get("id"))


def veto(it, review):
    if it.get("hold"):
        return "on hold: %s" % it["hold"]
    if review and (review.get("fix") or review.get("stage") not in VETO_FREE):
        return "the owner asked for changes or rejected it"
    return ""


def script_reasons(it, c, today, pre=None):
    """Checks on the script alone (also required before spending a voice render)."""
    out = []
    if (it.get("kind") or "long") not in ("long", "short"):
        out.append("unknown kind %s" % it.get("kind"))
    lang = str(it.get("lang") or "").split(".")[0]      # Shorts: "en.v3" -> channel "en" (posting path: scripts/gc_release.py, 2026-12-11)
    if lang not in (c.get("heard_languages") or []):
        out.append("nobody has listened to the %s voice yet (heard_languages)" % lang)
    try:
        S = json.load(open(script_path(it), encoding="utf-8"))
    except (OSError, ValueError):
        return out + ["script missing or unreadable"]
    q = (pre or AD.pre)(script_path(it))
    if not (q and q.get("pass") and q.get("critical") == 0):
        out.append("QC PRE is not a clean pass")
    src = S.get("sources") or []
    if not src:
        out.append("no sources")
    max_age = int(c.get("source_max_age_days", 90))
    for s in src:
        try:
            age = (today - datetime.date.fromisoformat(s["verified"])).days
            ok = str(s["url"]).startswith("https://") and 0 <= age <= max_age
        except (KeyError, TypeError, ValueError):
            ok = False
        if not ok:
            out.append("source not https or not verified in the last %d days: %s" % (max_age, str(s.get("url") if isinstance(s, dict) else s)[:80]))
            break
    if not S.get("disclosure"):
        out.append("no AI disclosure text")
    return out


def _norm(t):
    return re.sub(r"\W+", " ", str(t or "").lower()).strip()


def reasons(it, review, items, c=None, now=None, pre=None):
    """[] = may be published without human review."""
    c = config() if c is None else c
    today = (now or datetime.datetime.now(datetime.timezone.utc)).date()
    out = [] if enabled(c) else ["auto publishing is OFF or stopped"]
    if veto(it, review):
        out.append(veto(it, review))
    if it.get("stage") not in ("final_review", "approved"):
        out.append("no voiced render waiting (stage %s)" % it.get("stage"))
    out += script_reasons(it, c, today, pre)
    if not it.get("voiced_sha") or not os.path.exists(script_path(it)) or it["voiced_sha"] != AD.sha(script_path(it)):
        out.append("script is not the voiced version")
    post = (it.get("qc") or {}).get("post") or {}
    if not (post.get("pass") is True and (post.get("score") or 0) >= 75 and post.get("critical") == 0 and post.get("incomplete") is False):
        out.append("QC POST is not a complete clean pass >= 75")
    share = post.get("criteria") or {}
    low = sorted(k for k, m in MIN_SHARE.items() if not isinstance(share.get(k), (int, float)) or share[k] < m)
    if low and c.get("require_rendered_proof", True) is not False:   # owner 2026-12-10: POST >= 92 is enough
        out.append("not proven on the rendered file: " + ", ".join(low))
    twin = [x for x in items if x.get("id") != it.get("id") and x.get("upload")
            and (_norm(x.get("title")) == _norm(it.get("title")) or (x.get("slug"), x.get("lang"), x.get("kind")) == (it.get("slug"), it.get("lang"), it.get("kind")))]
    if not _norm(it.get("title")) or twin:
        out.append("no title, or duplicate of %s" % (twin[0]["id"] if twin else "?"))
    return out


def allows(it, review):
    return enabled() and not reasons(it, review, AD.load()["items"])


def may_voice(it, review):
    """"" or why the voice render may not start without the owner's visual approval."""
    c = config()
    if not enabled(c):
        return "auto publishing is OFF"
    out = ([veto(it, review)] if veto(it, review) else []) + script_reasons(it, c, datetime.date.today())
    return "; ".join(out)


def main():
    import release_gate as RG
    reviews = RG.fetch_reviews(None)
    items, c = AD.load()["items"], config()
    lines = ["auto publish: %s%s%s" % ("ON" if enabled(c) else "OFF", ", EMERGENCY STOP" if stopped(c) else "",
                                       "" if reviews is not None else ", owner decisions unreadable: nothing is published")]
    for it in items:
        why = reasons(it, (reviews or {}).get(it.get("id")), items, c)
        lines.append("- %s: %s" % (it.get("id"), "; ".join(why) or "eligible"))
    print("\n".join(lines))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
