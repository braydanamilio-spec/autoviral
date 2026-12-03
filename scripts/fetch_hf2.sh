#!/usr/bin/env zsh
# Wait for a hyperframes-test run and save its sample into voice-samples/hf-v2/
cd "${0:A:h}/.."
id="$1"
gh run watch "$id" --exit-status >/dev/null 2>&1; echo "run $id: $(gh run view "$id" --json conclusion -q .conclusion)"
mkdir -p voice-samples/hf-v2
gh run download "$id" -n hyperframes-sample -D voice-samples/hf-v2 && ls voice-samples/hf-v2
