#!/usr/bin/env zsh
# Collects YouTube refresh tokens. Usage: zsh scripts/yt_tokens.sh [KEY ...]   (default: PT_BR EN DE FR VI)
# KEY = PT_BR | EN | DE | FR | VI. Uses per-channel client YT_CLIENT_ID_<KEY> if set, else shared YT_CLIENT_ID.
# For each key: writes the consent URL to out/yt-auth-url.<KEY>.txt (Claude opens it in Chrome and clicks consent),
# listens on localhost:53682 up to 5 min, stores YT_REFRESH_TOKEN_<KEY> in .env (never printed).
# Re-run whenever a refresh token expires (Testing-mode apps: every 7 days). One key at a time is fine: zsh scripts/yt_tokens.sh VI
cd "${0:A:h}"
mkdir -p ../out
keys=("${@:u}"); [[ ${#keys} -eq 0 ]] && keys=(PT_BR EN DE FR VI)
for k in $keys; do
  k=${k//-/_}
  echo "== waiting for $k (Chrome consent) =="
  python3 yt_oauth_catch.py $k 53682
done
echo "All done."
