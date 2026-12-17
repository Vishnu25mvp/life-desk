#!/usr/bin/env bash
# Save progress without AI. Usage: bash scripts/save.sh "message"
set -euo pipefail
cd "$(dirname "$0")/.."
msg="${1:-checkpoint}"
{
  echo "# Snapshot $(date -u +%FT%TZ)"
  echo "Note: $msg"
  python3 scripts/task.py status
  echo; echo "## Uncommitted files at save time"; git status --short | head -40
  echo; echo "## Recent commits"; git log --oneline -5 2>/dev/null || true
} > docs/state/SNAPSHOT.md
git add -A
if git diff --cached --name-only | grep -E '(^|/)\.env$'; then
  echo "Refusing to commit .env"; exit 1
fi
git commit -m "$msg"
echo "Saved. Now run: git push"
