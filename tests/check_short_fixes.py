"""Shorts QC fixes: captions take the time their word is spoken; a card's rounded corners are not a sub-20 px text line."""
import os, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path[:0] = [os.path.join(R, "render"), os.path.join(R, "scripts")]
from templates import subs as S
st = [(i * .4, i * .4 + .3) for i in range(9)]
m = S.map_to_sub("That is 800 thousand input tokens for one document.", st, ["Input", "tokens,", "assumed", "example"])
assert m[0] == st[4] and m[1] == st[5], m                     # "Input" = when "input" is said (was the time of "That")
assert all(a[0] <= b[0] for a, b in zip(m, m[1:])), m          # unmatched words stay in order
from PIL import Image, ImageDraw, ImageFont
import qc_post as Q
im = Image.new("RGB", (1080, 1920), (10, 12, 20)); d = ImageDraw.Draw(im)
d.rounded_rectangle((100, 500, 980, 1000), 40, outline=(255, 160, 60), width=6)
try: f = ImageFont.truetype(os.path.join(R, "render", "assets", "fonts", "Anton-Regular.ttf"), 120)
except OSError: f = ImageFont.load_default()
d.text((200, 640), "40 x 20K", font=f, fill=(255, 200, 80))
v = Q.frame_visual(im, 1.0, Q.ZONE_SHORT)
assert v["minline"] >= 20, v["minline"]                        # the corner arcs hugging the border rows are not text
print("ok: word-matched caption times; card corners are not counted as small text")
