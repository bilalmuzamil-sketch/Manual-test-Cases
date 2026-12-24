#!/bin/bash
# Kept so every old note that says "run recall.sh" still works. The search itself is recall.py.
exec python3 "$(dirname "$0")/recall.py" "$@"
