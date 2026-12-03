#!/usr/bin/env python3
"""Write the token blocks of every stylesheet from design/tokens.json (stdlib only).
python3 design/build_tokens.py          rewrite the blocks between /*tokens:start*/ and /*tokens:end*/
python3 design/build_tokens.py --check  fail on stale blocks or raw hex outside blocks / the allow list"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open(os.path.join(ROOT, "design", "tokens.json"), encoding="utf-8"))
C = T["color"]
BLOCK = re.compile(r"(/\*tokens(?P<part>-light)?:start\*/\n).*?(/\*tokens(?P=part)?:end\*/)", re.S)


def decl(names, theme):
    """names: ["bg", ...] or [("panel", "s1"), ...] (css name, token)."""
    pairs = [(n, n) if isinstance(n, str) else n for n in names]
    return "".join("--%s:%s;" % (css, C[tok][theme]) for css, tok in pairs)


def apps():
    names = "bg s1 s2 bd text muted dim acc onacc hov feat free bad purple inp code".split()
    return (":root{%s--hbg:color-mix(in srgb,var(--bg) 88%%,transparent);--r:%s;--max:1060px;--mono:%s}\n" % (decl(names, 0), T["radius"], T["mono"])
            + ":root[data-theme=light]{color-scheme:light;%s}\n" % decl(names, 1))


def dashboard():
    names = [("bg", "bg"), ("panel", "s1"), ("panel2", "s2"), ("line", "bd"), ("line2", "bd2"), ("fg", "text"), ("mut", "muted"),
             ("ac", "acc"), ("ac-t", "acc"), ("on-ac", "onacc"), ("ok", "free"), ("warn", "feat"), ("bad", "bad"), ("purple", "purple"),
             ("info", "info"), ("warm", "warm")]
    tint = "--ac-bg:color-mix(in srgb,var(--ac) 8%,transparent);"
    return (":root{color-scheme:dark;%s%s--r:%s;--rb:11px;--sh:0 18px 40px rgba(0,0,0,.55);--bd:%s;--hd:var(--bd);--mono:%s}\n"
            % (decl(names, 0), tint, T["radius"], T["sans"], T["mono"])
            + ":root[data-theme=light]{color-scheme:light;%s--sh:0 10px 28px -12px rgba(0,0,0,.2)}\n" % decl(names, 1))


SITE_NAMES = "bg s1 s2 bd text muted dim acc acc2 onacc hov feat free bad purple bgd".split()


def cats(theme, prefix=""):
    return "".join('%s[data-cat="%s"]{--tc:%s;--tc-1:%s;--tc-2:%s}\n' % ((prefix, k) + tuple(v[theme])) for k, v in T["category"].items() if k[0] != "_")


def site():
    return ":root{%s--r:%s;--max:1160px;--mono:%s}\n" % (decl(SITE_NAMES, 0), T["radius"], T["mono"]) + cats(0)


def site_light():
    return ":root[data-theme=light]{%s}\n" % decl(SITE_NAMES, 1) + cats(1, ":root[data-theme=light] ")


TARGETS = {"site/static/style.css": (site, site_light), "site/apps/static/apps.css": (apps,), "dashboard/css/app.css": (dashboard,)}


def main(check):
    bad = []
    for rel, make in TARGETS.items():
        path = os.path.join(ROOT, rel)
        src = open(path, encoding="utf-8").read()
        if len(BLOCK.findall(src)) != len(make):
            bad.append("%s: needs %d token blocks" % (rel, len(make)))
            continue
        new = BLOCK.sub(lambda m: m.group(1) + make[1 if m.group("part") else 0]() + m.group(3), src)
        if new != src:
            if check:
                bad.append("%s: token block is stale, run design/build_tokens.py" % rel)
            else:
                open(path, "w", encoding="utf-8").write(new)
    for rel in T["checked"]:
        src = BLOCK.sub("", open(os.path.join(ROOT, rel), encoding="utf-8").read())
        allow = set(T["allow"]["any"]) | set(T["allow"].get(rel, []))
        for n, line in enumerate(src.split("\n"), 1):
            for h in re.findall(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b(?![\w-])", line):
                if h.lower() not in allow and re.search(r"[:\s,(]" + re.escape(h), line):
                    bad.append("%s: raw %s (line %d outside block)" % (rel, h, n))
    print("\n".join(bad) or "tokens ok")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv))
