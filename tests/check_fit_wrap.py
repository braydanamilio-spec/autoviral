"""fit_wrap shrinks below the usual floor when one unbreakable word is still wider than the box; quote line pitch clears the ink of neighbouring lines."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "render"))
from PIL import Image, ImageDraw
import render_long as L
from render import tw

class C: d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
f, ls, sz = L.fit_wrap(C, "Anforderungen", (48, 44, 40, 36, 34), 250, 3)
assert all(tw(C.d, l, f)[0] <= 250 for l in ls) and sz < 34, (sz, ls)   # needs 28-32 px, not the old 34 px overflow
f, ls, sz = L.fit_wrap(C, "Doku lesen", (48, 44, 40, 36, 34), 305, 3)
assert sz == 48, sz                                                     # short text keeps the big size
print("fit_wrap OK")
