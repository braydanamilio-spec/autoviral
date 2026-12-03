#!/usr/bin/env zsh
# Wait for a render-long run, print the POST score + fix list, save the mp4 into voice-samples/review/<id>/
cd "${0:A:h}/.."
id="$1"
gh run watch "$id" --exit-status >/dev/null 2>&1; echo "run $id: $(gh run view "$id" --json conclusion -q .conclusion)"
gh run view "$id" --log 2>/dev/null | grep -E 'POST [0-9]|fix:' | grep -v Deprecation | sed -E 's/.*Z //' | tail -n 14 > "$TMPDIR/qc-$id.txt"
cat "$TMPDIR/qc-$id.txt"
mkdir -p "voice-samples/review/$id"
cp "$TMPDIR/qc-$id.txt" "voice-samples/review/$id/qc.txt"
gh run download "$id" -n long-context-windows-vi -D "voice-samples/review/$id" && ls "voice-samples/review/$id"
