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
# every long-<slug>-<lang> (+ qc-post-*) artifact of the run, any topic; gh puts each pattern match in its own folder -> flatten
d="voice-samples/review/$id"
gh run download "$id" -p 'long-*' -p 'qc-post-*' -D "$d" || { echo "no long-*/qc-post-* artifacts in run $id"; exit 1; }
for sub in "$d"/*(/N); do mv -f "$sub"/* "$d"/ 2>/dev/null; rmdir "$sub" 2>/dev/null; done
ls "$d"
