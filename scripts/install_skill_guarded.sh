#!/usr/bin/env bash
# install_skill_guarded.sh — Install a skill from a git URL or local path,
# then run the security guard scan before allowing it into the workspace.
#
# Usage:
#   ./scripts/install_skill_guarded.sh <source> [skill-name]
#
#   <source>      Git URL (https://... or git@...) or local directory path
#   [skill-name]  Destination folder name under skills/ (default: basename of source)
#
# Examples:
#   ./scripts/install_skill_guarded.sh https://github.com/user/my-skill.git
#   ./scripts/install_skill_guarded.sh /path/to/local/skill my-skill
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <git-url-or-local-path> [skill-name]"
  exit 1
fi

SOURCE="$1"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SKILLS_DIR="$ROOT/skills"

# Derive skill name
if [[ $# -ge 2 ]]; then
  SKILL_NAME="$2"
else
  SKILL_NAME="$(basename "$SOURCE" .git)"
fi

DEST="$SKILLS_DIR/$SKILL_NAME"

if [[ -e "$DEST" ]]; then
  echo "Error: $DEST already exists. Remove it first or specify a different skill name."
  exit 1
fi

mkdir -p "$SKILLS_DIR"

echo "[1/3] Installing skill: $SKILL_NAME"
if [[ "$SOURCE" == http* || "$SOURCE" == git@* ]]; then
  git clone --depth=1 "$SOURCE" "$DEST"
else
  cp -r "$SOURCE" "$DEST"
fi

echo "[2/3] Running security guard scan"
python3 "$ROOT/scripts/skill_guard.py" --workspace "$ROOT" --only "$DEST"

echo "[3/3] OK — $SKILL_NAME installed and passed guard"
