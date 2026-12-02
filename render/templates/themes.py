"""Visual themes: pure data. Semantic colour keys stay the same in every theme (cyan = primary accent, yellow = highlight,
green = good, red = bad, orange = warm, white = text ink, dim = muted) so every scene template works in every theme.
face: sans | serif | mono | round  (picked from system fonts, with Linux fallbacks, in render.py FACES)."""

THEMES = {
    "neon":      dict(bg=(10, 14, 26),  haze=[(14, 40, 62), (34, 20, 56)], pattern="grid", face="sans", ticks=True, glow=True, r=18,
                      cyan=(34, 211, 238), yellow=(250, 204, 21), green=(74, 222, 128), red=(248, 80, 80), orange=(251, 146, 60), white=(230, 237, 247), dim=(90, 105, 135)),
    "sunrise":   dict(bg=(28, 14, 38),  haze=[(110, 38, 58), (58, 30, 96)], pattern="diag", face="round", ticks=False, glow=True, r=26,
                      cyan=(255, 138, 101), yellow=(255, 213, 110), green=(142, 226, 170), red=(255, 92, 122), orange=(255, 170, 90), white=(255, 240, 232), dim=(160, 120, 140)),
    "matrix":    dict(bg=(3, 12, 6),    haze=[(0, 40, 20), (0, 20, 10)], pattern="scan", face="mono", ticks=True, glow=True, r=6,
                      cyan=(0, 255, 120), yellow=(190, 255, 60), green=(0, 200, 90), red=(255, 70, 70), orange=(255, 170, 0), white=(200, 255, 215), dim=(40, 120, 76)),
    "blueprint": dict(bg=(14, 48, 110), haze=[(24, 70, 150), (10, 36, 90)], pattern="blueprint", face="sans", ticks=True, glow=False, r=4,
                      cyan=(210, 235, 255), yellow=(255, 230, 120), green=(150, 235, 200), red=(255, 130, 130), orange=(255, 190, 120), white=(240, 248, 255), dim=(120, 160, 215)),
    "paper":     dict(bg=(244, 238, 224), haze=[(250, 246, 236), (238, 230, 212)], pattern="ruled", face="serif", ticks=False, glow=False, r=10, light=True,
                      panel=(255, 252, 244), line=(214, 206, 188), off=(226, 218, 200), subbg=(34, 32, 40), subtxt=(250, 245, 232), subline=(70, 66, 80),
                      cyan=(26, 86, 160), yellow=(205, 118, 0), green=(30, 140, 90), red=(200, 50, 50), orange=(220, 100, 30), white=(34, 32, 40), dim=(150, 142, 125)),
    "aurora":    dict(bg=(8, 16, 34),   haze=[(0, 120, 120), (110, 40, 160)], pattern="none", face="round", ticks=False, glow=True, r=28,
                      cyan=(110, 240, 220), yellow=(250, 230, 130), green=(130, 250, 170), red=(255, 110, 160), orange=(255, 170, 130), white=(236, 246, 255), dim=(120, 140, 180)),
    "arcade":    dict(bg=(22, 8, 40),   haze=[(60, 10, 80), (10, 30, 70)], pattern="pixel", face="mono", ticks=True, glow=True, r=4,
                      cyan=(0, 240, 255), yellow=(255, 230, 0), green=(80, 255, 120), red=(255, 50, 120), orange=(255, 150, 40), white=(250, 240, 255), dim=(130, 100, 170)),
    "minimal":   dict(bg=(12, 12, 14),  haze=[(18, 18, 22), (14, 14, 18)], pattern="none", face="sans", ticks=False, glow=False, r=14,
                      cyan=(240, 240, 245), yellow=(255, 214, 10), green=(120, 230, 140), red=(255, 90, 90), orange=(255, 160, 60), white=(240, 240, 245), dim=(110, 110, 122)),
    "candy":     dict(bg=(252, 232, 240), haze=[(255, 245, 250), (240, 220, 250)], pattern="dots", face="round", ticks=False, glow=False, r=26, light=True,
                      panel=(255, 255, 255), line=(236, 200, 220), off=(244, 214, 230), subbg=(50, 30, 70), subtxt=(255, 245, 250), subline=(90, 60, 120),
                      cyan=(140, 70, 220), yellow=(230, 150, 0), green=(0, 160, 125), red=(235, 50, 100), orange=(245, 105, 55), white=(50, 30, 70), dim=(176, 146, 176)),
    "ember":     dict(bg=(14, 8, 8),    haze=[(90, 20, 10), (60, 40, 0)], pattern="diag", face="sans", ticks=True, glow=True, r=12,
                      cyan=(255, 120, 40), yellow=(255, 210, 80), green=(140, 220, 120), red=(255, 60, 60), orange=(255, 160, 50), white=(255, 238, 225), dim=(140, 98, 88)),
}
ORDER = ["neon", "sunrise", "matrix", "blueprint", "paper", "aurora", "arcade", "minimal", "candy", "ember"]
MOTIONS = ["smooth", "pop", "snap", "spring"]
TRANSITIONS = ["fade", "slide", "wipe", "cut"]
MUSIC = {"lofi": 78, "synthwave": 110, "chill": 90, "upbeat": 124, "ambient": 70}   # name -> bpm; mp3 optional in assets/music/<name>.mp3
HOOKS = ["hook", "hookq", "shock"]
