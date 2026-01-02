#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"

if [[ $# -lt 1 ]]; then
  echo "Usage: $(basename "$0") <skill-path-or-name>"
  exit 1
fi

SKILL_INPUT="$1"
if [[ "$SKILL_INPUT" == */* ]]; then
  SKILL_PATH="$ROOT_DIR/$SKILL_INPUT"
else
  SKILL_PATH="$ROOT_DIR/skills/$SKILL_INPUT"
fi

mkdir -p "$ROOT_DIR/dist"

python3 "$CODEX_HOME/skills/.system/skill-creator/scripts/package_skill.py" \
  "$SKILL_PATH" \
  "$ROOT_DIR/dist"
