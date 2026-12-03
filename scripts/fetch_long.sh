#!/usr/bin/env zsh
# Wait for a render-long run (light polling: 1 API call / 90 s, avoids GitHub rate limits),
# print the POST score + fix list, save qc.txt + mp4 into voice-samples/review/<id>/
cd "${0:A:h}/.."
id="$1"
while :; do
  st="$(gh run view "$id" --json status,conclusion -q '.status+" "+.conclusion' 2>/dev/null)"
  case "$st" in completed*) break ;; esac
  sleep 90
done
echo "run $id: $st"
gh run view "$id" --log 2>/dev/null | grep -E 'POST [0-9]|fix:' | grep -v Deprecation | sed -E 's/.*Z //' | tail -n 14 > "$TMPDIR/qc-$id.txt"
cat "$TMPDIR/qc-$id.txt"
mkdir -p "voice-samples/review/$id"
cp "$TMPDIR/qc-$id.txt" "voice-samples/review/$id/qc.txt"
gh run download "$id" -n long-context-windows-vi -D "voice-samples/review/$id" && ls "voice-samples/review/$id"
