#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [[ $# -lt 1 ]]; then
  echo "Usage: $(basename "$0") <skill-path-or-name>"
  exit 1
fi

python3 "$ROOT_DIR/scripts/package.py" "$1"
