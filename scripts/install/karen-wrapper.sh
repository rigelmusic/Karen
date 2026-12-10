#!/usr/bin/env bash
# karen-wrapper.sh — symlinked to ~/.local/bin/karen.
# Activates the managed venv and execs the real karen CLI.

KAREN_HOME="${KAREN_HOME:-$HOME/.karen}"
VENV="$KAREN_HOME/.venv"

if [[ ! -d "$VENV" ]]; then
    echo "karen: venv not found at $VENV" >&2
    echo "Re-run the installer: curl -fsSL https://open-jarvis.github.io/OpenJarvis/install.sh | bash" >&2
    exit 1
fi

exec "$VENV/bin/karen" "$@"
