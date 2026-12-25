#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
core=${STREAMARR_ROOT:-../streamarr}
out="$PWD/site"
(cd "$core/docs" && uv run --frozen mkdocs build --strict --site-dir "$out")
PYTHONPATH="$core" python3 -B -m unittest test_installer
PYTHONPATH="$core" python3 -B installer.py
unset GH_TOKEN
yarn build
python3 check-sharing.py
test ! -e site/demo
