#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
core=${STREAMARR_ROOT:-../streamarr}
out="$PWD/site"
(cd "$core/docs" && uv run --frozen mkdocs build --strict --site-dir "$out")
cp "$core/deployment/docker/docker-compose.yml" site/compose.yaml
cp "$core/deployment/docker/.env.example" site/streamarr.env.example
cp "$core/deployment/docker/"{manage.sh,gaming.yaml,transcoding.yaml,runner.yaml,runner-gaming.yaml} site/
yarn build
python3 check-sharing.py
test ! -e site/demo
