#!/usr/bin/env zsh
# Wait (1 API call / 60 s) for the newest site-deploy run, then print its result and failing lines.
cd "${0:A:h}/.."
id="${1:-$(gh run list --workflow=site-deploy.yml --limit 1 --json databaseId -q '.[0].databaseId')}"
while :; do
  st="$(gh run view "$id" --json status,conclusion -q '.status+" "+.conclusion' 2>/dev/null)"
  case "$st" in completed*) break ;; esac
  sleep 60
done
echo "site-deploy $id: $st"
case "$st" in *success*) exit 0 ;; esac
gh run view "$id" --log-failed 2>/dev/null | grep -v Deprecation | grep -iE 'FAIL|error|Traceback|assert' | sed -E 's/^[^\t]*\t[^\t]*\t[^ ]* //' | cut -c1-200 | sort | uniq -c | sort -rn | head -n 30
