#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
core=${STREAMARR_ROOT:-../streamarr}
out="$PWD/site"
(cd "$core/docs" && uv run --frozen mkdocs build --strict --site-dir "$out")
cp "$core/deployment/docker/docker-compose.yml" site/compose.yaml
cp "$core/deployment/docker/.env.example" site/streamarr.env.example
cp "$core/deployment/docker/"{gaming.yaml,runner.yaml,runner-gaming.yaml} site/
bash "$core/deployment/streamarr.sh" --bundle > site/streamarr.sh
bash -n site/streamarr.sh
(cd site && sha256sum streamarr.sh > streamarr.sh.sha256)
yarn build
python3 check-sharing.py
test ! -e site/demo
