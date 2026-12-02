#!/usr/bin/env bash
# Same regex as scripts/sync.sh, applied to all tracked files in CI.
set -u
RE='sk_[a-f0-9]{20,}|AIza[0-9A-Za-z_-]{20}|AQ\.Ab8R|gh[opsu]_[A-Za-z0-9]{20}|github_pat_[A-Za-z0-9_]{20}|GOCSPX|EAA[A-Za-z0-9]{40,}|[A-Za-z0-9._-]+@gmail\.com|-----BEGIN [A-Z ]*PRIVATE|refresh_token.{0,5}[A-Za-z0-9_-]{30,}|ya29\.[0-9A-Za-z_-]{20,}|1//0[0-9A-Za-z_-]{30,}|[0-9]{8,10}:AA[A-Za-z0-9_-]{33}|AKIA[0-9A-Z]{16}|xox[bpa]-[0-9A-Za-z-]{10,}|(API_KEY|SECRET|TOKEN)[A-Z_]*=[A-Za-z0-9_./+-]{24,}'
hits=$(git ls-files -z | xargs -0 grep -InE "$RE" 2>/dev/null | grep -v -e 'scripts/make-public.sh' -e 'scripts/sync.sh' -e 'tests/scan_secrets.sh' -e 'email@gmail.com' | grep -v -E '^dashboard/config\.js:[0-9]+:.*authDomain:' | grep -v -E '^dashboard/config\.js:[0-9]+:.*(authDomain|apiKey):' | sed -E 's/(.{0,60}).*/\1/' | cut -d: -f1,2 || true)
if [ -n "$hits" ]; then echo "POSSIBLE SECRET (file:line only, content hidden):"; echo "$hits"; exit 1; fi
if git ls-files | grep -E '(^|/)(\.env|firestore\.rules|service-account.*\.json|.*\.key)$'; then echo "forbidden file tracked"; exit 1; fi
echo "secret scan clean"
