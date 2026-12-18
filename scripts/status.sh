#!/usr/bin/env bash
# make status - onde eu parei?
set -uo pipefail
cd "$(dirname "$0")/.."
R="\033[91m"; N="\033[1m"; F="\033[0m"
[ -f .env ] && set -a && . ./.env && set +a
if ! docker info >/dev/null 2>&1; then echo; echo -e "  ${R}❌${F} O Docker nao responde. Ele esta aberto? (make verificar)"; echo; exit 1; fi
saude=$(docker inspect -f '{{if .State.Health}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}' jornada_dados_ds_plataformas_jupyter 2>/dev/null || echo ausente)
if [ "$saude" != healthy ]; then
  echo; echo -e "  ${N}JupyterLab${F}: $saude"; echo; echo "  Suba o ambiente com make subir."; echo; exit 0
fi
docker compose exec -T -e PORTA_JUPYTER="${PORTA_JUPYTER:-9388}" jupyter python -m liga.trilha status
