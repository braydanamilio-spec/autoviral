#!/usr/bin/env zsh
# AutoViral one-entry CLI for any agent or human (needs `gh` authenticated; runs on the owner's Mac shell).
# Heavy work always runs on GitHub Actions; this script only dispatches, waits lightly and fetches.
#   zsh scripts/av.sh status                         # last runs of every workflow
#   zsh scripts/av.sh qc <slug> <lang>               # PRE gate locally (script only, cheap)
#   zsh scripts/av.sh render <slug> <lang> [hf] [sound]   # dispatch render-long (hf/sound: true|false)
#   zsh scripts/av.sh batch [--draft] <lang> <slug...>  # --draft = SILENT draft (owner approves before voice); PRE gate (>= 92) each render/long/<slug>.<lang>.json, dispatch render-long for every passing slug in parallel (hf+sound)
#   zsh scripts/av.sh fetch <runId>                  # wait (1 call/90 s), print POST + fixes, save mp4 to voice-samples/review/<runId>/
#   zsh scripts/av.sh deploy                         # force site + admin deploy
#   zsh scripts/av.sh push "<message>" <files...>    # commit ONLY the given files, rebase with autostash, push
#   zsh scripts/av.sh post <runId>                   # Actions: draft blog post(s) from a render-long run (QC POST >= 92 only) -> review queue
#   zsh scripts/av.sh post local <runId> [--example]  # same from voice-samples/review/<runId>/ (light: 3-6 frame grabs)
#   zsh scripts/av.sh post status|preview|approve|publish <slug.lang> [...]   # scripts/video_to_post.py (publish needs --yt <id> --send)
#   zsh scripts/av.sh comment <slug.lang|videoId> [--send]   # comment hook + post link under the video (YT + FB); dry-run unless --send
#   zsh scripts/av.sh describe <slug.lang|videoId> [--send]  # add the post link to the video descriptions; dry-run unless --send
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
  batch)   draft=false; [ "$1" = "--draft" ] && { draft=true; shift; }
           lang="$1"; shift; [ $# -gt 0 ] || { echo "usage: av.sh batch [--draft] <lang> <slug...>"; exit 1; }
           n=0
           for slug in "$@"; do
             f="render/long/$slug.$lang.json"
             [ -f "$f" ] || { echo "SKIP $slug: $f missing"; continue; }
             pre="$(python3 scripts/qc_pre.py "$f" | grep -m1 ' PRE ')"
             if print -r -- "$pre" | grep -q 'PASS'; then
               gh workflow run render-long.yml -f slug="$slug" -f langs="$lang" -f qc=report -f hf=true -f sound=true -f draft="$draft" && echo "DISPATCHED $slug.$lang (draft=$draft)" && n=$((n + 1))
             else echo "SKIP $slug: $pre"; fi
           done
           if [ $n -gt 0 ]; then sleep 10; gh run list --workflow=render-long.yml --limit $n; else echo "nothing dispatched"; fi ;;
  fetch)   zsh scripts/fetch_long.sh "$1" ;;
  deploy)  gh workflow run site-deploy.yml -f force=true && echo "site-deploy dispatched" ;;
  push)    msg="$1"; shift; [ $# -gt 0 ] || { echo "list the files to commit"; exit 1; }
           git add -- "$@" && git commit -qm "$msg" && git pull -q --rebase --autostash && git push -q && git log --oneline -1 ;;
  post)    sub="${1:-status}"
           if [[ "$sub" == <-> ]]; then gh workflow run video-post.yml -f run_id="$sub" && echo "video-post dispatched for run $sub"
           elif [ "$sub" = local ]; then run="$2"; shift 2; dir="voice-samples/review/$run"; mp4=$(ls "$dir"/*.mp4 | head -1); b=$(basename "$mp4" .mp4)
             python3 scripts/video_to_post.py build --script "render/long/$b.json" --words "$dir/$b.words.json" --mp4 "$mp4" --thumb "$dir/$b.thumb.png" \
               --qc "$dir/qc.txt" --run "$run" "$@"
           else shift; python3 scripts/video_to_post.py "$sub" "$@"; fi ;;
  comment|describe) python3 scripts/social_link.py "$cmd" "$@" ;;
  *)       sed -n '2,16p' "$0" ;;
esac
