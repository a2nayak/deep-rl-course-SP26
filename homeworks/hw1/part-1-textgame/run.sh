#!/usr/bin/env bash

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

NOTEBOOK="$SCRIPT_DIR/my_game.ipynb"
PYFILE="$SCRIPT_DIR/my_game.py"
python -m nbconvert --to script "$NOTEBOOK"
python "$PYFILE"