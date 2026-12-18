#!/usr/bin/env bash
# make cenario / dica / cenarios / conferir c= : o motor dos chamados.
set -uo pipefail
cd "$(dirname "$0")/.."
[ -f .env ] && set -a && . ./.env && set +a
bash scripts/esperar.sh || exit 1
docker compose exec -T -e PORTA_JUPYTER="${PORTA_JUPYTER:-9388}" jupyter python -m liga.cenarios "$@"
