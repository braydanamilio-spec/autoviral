#!/usr/bin/env bash
# Point git at the repo hooks (pre-push runs tests/prepush.sh). Safe to run any time: git config only.
cd "$(dirname "$0")/.." || exit 1
chmod +x .githooks/* tests/prepush.sh
git config core.hooksPath .githooks && echo "hooks installed: core.hooksPath=.githooks"
