"""Stateless variety planner: picks theme / motion / transition / music / hook-type per episode so consecutive episodes of the same
channel (= language) never share theme or hook type. Seed = (slug, lang, episode number). Override any field with S["style"]."""
import hashlib, re
from . import themes as TH

def _h(*parts): return int(hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest(), 16)

def episode_no(S):
    m = re.search(r"(\d+)", str(S.get("ep", ""))); return int(m.group(1)) if m else 0

def plan(S, slug=""):
    """Return dict(theme, motion, transition, music, hook, format). Consecutive episodes (ep, ep+1) differ in theme, hook, motion, transition."""
    lang, ep = S.get("lang", "en"), episode_no(S)
    base = _h("lang", lang) % len(TH.ORDER)
    stride = 3                                    # coprime with len(ORDER)=10 -> a full cycle before any repeat
    theme = TH.ORDER[(base + ep * stride) % len(TH.ORDER)]
    hook = TH.HOOKS[(_h("hook", lang) + ep) % len(TH.HOOKS)]
    motion = TH.MOTIONS[(_h("motion", lang) + ep * 3) % len(TH.MOTIONS)]
    trans = TH.TRANSITIONS[(_h("trans", lang) + ep * 3 + 1) % len(TH.TRANSITIONS)]
    music = sorted(TH.MUSIC)[_h("music", lang, slug, ep) % len(TH.MUSIC)]
    p = dict(theme=theme, motion=motion, transition=trans, music=music, hook=hook, format="9:16")
    p.update({k: v for k, v in (S.get("style") or {}).items() if v})
    return p
