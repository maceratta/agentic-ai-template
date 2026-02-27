#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

missing=0

check_bin() {
  local b="$1"
  if command -v "$b" >/dev/null 2>&1; then
    echo "[ok] bin: $b"
  else
    echo "[missing] bin: $b"
    missing=1
  fi
}

check_file() {
  local f="$1"
  if [[ -f "$f" ]]; then
    echo "[ok] file: $f"
  else
    echo "[missing] file: $f"
    missing=1
  fi
}

echo "== Binary checks =="
for b in git gh whisper ffmpeg curl python3; do
  check_bin "$b"
done

echo "\n== Optional workflow binaries =="
for b in rg; do
  if command -v "$b" >/dev/null 2>&1; then
    echo "[ok] optional bin: $b"
  else
    echo "[warn] optional bin missing: $b"
  fi
done

echo "\n== Workspace file checks =="
check_file "$ROOT/IDENTITY.md"
check_file "$ROOT/USER.md"
check_file "$ROOT/SOUL.md"
check_file "$ROOT/AGENTS.md"

echo "\n== Git remote =="
if git remote get-url origin >/dev/null 2>&1; then
  echo "[ok] origin: $(git remote get-url origin)"
else
  echo "[missing] git remote origin"
  missing=1
fi

if [[ "$missing" -eq 0 ]]; then
  echo "\nAll required checks passed."
else
  echo "\nSome required checks failed."
  exit 1
fi
