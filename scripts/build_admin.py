#!/usr/bin/env python3
"""Build the post-login admin bundle: dashboard/src/{shell.html,i18n.js,modules} -> dashboard/js/app/main.js.
The public /admin/ page holds only the login card (index.html + js/login.js); this bundle is fetched by login.js
only after Google sign-in + email_verified + an owner-only Firestore read succeed.
  python3 scripts/build_admin.py          # write the bundle
  python3 scripts/build_admin.py --check  # exit 1 if the committed bundle is stale (CI)"""
import os, re, sys, json
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dashboard')
MODS = ['i18n', 'vault', 'core', 'views', 'views2', 'views3', 'views4', 'views5','views6', 'views7', 'views8', 'views9', 'views10', 'icons', 'app']
OUT = os.path.join(D, 'js', 'app', 'main.js')

def strip(js):
    out = []
    for l in js.split('\n'):
        s = l.strip()
        if not s or s.startswith('//') or (s.startswith('/*') and s.endswith('*/')):
            continue
        out.append(s)
    return '\n'.join(out)

def build():
    shell = open(os.path.join(D, 'src', 'shell.html'), encoding='utf-8').read()
    shell = re.sub(r'>\s+<', '><', shell.strip())
    head = ('/* AutoViral admin app — loaded only after owner sign-in. */\n'
            '(function(){var g=document.getElementById("gate");(g||document.body.firstChild).insertAdjacentHTML("afterend",' + json.dumps(shell, ensure_ascii=False) + ')})();\n')
    body = '\n'.join(';' + strip(open(os.path.join(D, 'src', m + '.js'), encoding='utf-8').read()) for m in MODS)
    return head + body + '\n'

if __name__ == '__main__':
    js = build()
    if '--check' in sys.argv:
        cur = open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else ''
        if cur != js:
            print('admin bundle stale: run python3 scripts/build_admin.py'); sys.exit(1)
        print('admin bundle up to date'); sys.exit(0)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(js)
    print('wrote', os.path.relpath(OUT), len(js.encode()), 'bytes')
