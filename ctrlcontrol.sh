#!/usr/bin/env bash
dir="$(dirname "$(readlink -f "$0")")"
exec "$dir/.venv/bin/python" "$dir/ctrlcontrol.py" "$@"
