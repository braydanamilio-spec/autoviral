#!/usr/bin/env zsh
# Wait for a hyperframes-test run and save its sample into voice-samples/hf-v2/
cd "${0:A:h}/.."
id="$1"
while [ "$(gh run view "$id" --json status -q .status 2>/dev/null)" != completed ]; do sleep 90; done; echo "run $id done"
mkdir -p voice-samples/hf-v2
gh run download "$id" -n hyperframes-sample -D voice-samples/hf-v2 && ls voice-samples/hf-v2
