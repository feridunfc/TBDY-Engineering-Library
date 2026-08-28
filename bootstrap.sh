#!/usr/bin/env bash
set -euo pipefail
REPO="${1:-feridunfc/TBDY-Engineering-Library}"
command -v git >/dev/null; command -v gh >/dev/null
python3 scripts/validate_library.py
if [ ! -d .git ]; then git init; git branch -M main; fi
git add .
if ! git diff --cached --quiet; then git commit -m "Genesis: TBDY Engineering Library governance system"; fi
if ! gh repo view "$REPO" >/dev/null 2>&1; then gh repo create "$REPO" --public --source . --remote origin --push
else git remote get-url origin >/dev/null 2>&1 || git remote add origin "https://github.com/$REPO.git"; git push -u origin main; fi
echo "Ready: https://github.com/$REPO"
