Request files owned by session `security`; the `website` session copies this folder to `site/public/.well-known/` in build.py.
IMPORTANT: firebase.json `ignore` contains "**/.*" which silently drops `.well-known` from deploys. Replace it with ["firebase.json","**/node_modules/**","**/.*" except .well-known] i.e. use:
  "ignore": ["firebase.json", "**/node_modules/**", "**/.git/**", "**/.DS_Store"]
(and keep the dotfile protection by not shipping other dotfiles in site/public). See docs/SECURITY.md section 3.
