#!/usr/bin/env zsh
# AutoViral one-entry CLI for any agent or human (needs `gh` authenticated; runs on the owner's Mac shell).
# Heavy work always runs on GitHub Actions; this script only dispatches, waits lightly and fetches.
#   zsh scripts/av.sh status                         # last runs of every workflow
#   zsh scripts/av.sh qc <slug> <lang>               # PRE gate locally (script only, cheap)
#   zsh scripts/av.sh render <slug> <lang> [hf] [sound]   # dispatch render-long (hf/sound: true|false)
#   zsh scripts/av.sh fetch <runId>                  # wait (1 call/90 s), print POST + fixes, save mp4 to voice-samples/review/<runId>/
#   zsh scripts/av.sh deploy                         # force site + admin deploy
#   zsh scripts/av.sh push "<message>" <files...>    # commit ONLY the given files, rebase with autostash, push
set -e
cd "${0:A:h}/.."
cmd="${1:-help}"; shift || true
case "$cmd" in
  status)  gh run list --limit 12 ;;
  qc)      python3 scripts/qc_pre.py "render/long/$1.$2.json" ;;
  render)  slug="$1"; lang="$2"; hf="${3:-true}"; snd="${4:-true}"
           gh workflow run render-long.yml -f slug="$slug" -f langs="$lang" -f qc=report -f hf="$hf" -f sound="$snd" -f draft=false
           sleep 10; id="$(gh run list --workflow=render-long.yml --limit 1 --json databaseId -q '.[0].databaseId')"
           echo "RUN $id  (next: zsh scripts/av.sh fetch $id)" ;;
  fetch)   zsh scripts/fetch_long.sh "$1" ;;
  deploy)  gh workflow run site-deploy.yml -f force=true && echo "site-deploy dispatched" ;;
  push)    msg="$1"; shift; [ $# -gt 0 ] || { echo "list the files to commit"; exit 1; }
           git add -- "$@" && git commit -qm "$msg" && git pull -q --rebase --autostash && git push -q && git log --oneline -1 ;;
  *)       sed -n '2,10p' "$0" ;;
esac
