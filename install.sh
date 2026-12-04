#!/usr/bin/env bash
# Install repo-security-toolkit DSH skill (Linux/macOS).
set -e
cd "$(dirname "$0")"

PY="${DSH_PYTHON:-}"
if [ -z "$PY" ]; then
  for d in "$HOME"/.dsh/dsh-runtimes/*/dependencies/python/python.exe "$HOME"/.dsh/dsh-runtimes/*/dependencies/python/bin/python3; do
    [ -x "$d" ] && PY="$d" && break
  done
fi
[ -z "$PY" ] && PY="$(command -v python3 || command -v python)"

echo "Using python: $PY"
"$PY" install.py "$@"

echo
echo "Done. Restart DSH or open a new session to pick up the skill."
