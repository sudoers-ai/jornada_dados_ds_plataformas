#!/usr/bin/env bash
# Junta num relatorio tudo que o instrutor precisa. Copie a saida e mande.
set -uo pipefail
cd "$(dirname "$0")/.."
linha() { echo; echo "==================== $1 ===================="; }
linha "sistema"; uname -a; docker --version 2>&1; docker compose version 2>&1; make --version 2>&1 | head -1
echo "memoria do Docker: $(( $(docker info --format '{{.MemTotal}}' 2>/dev/null || echo 0) / 1024 / 1024 )) MB"
linha ".env"; [ -f .env ] && cat .env || echo "(sem .env)"
linha "container"; docker ps -a --filter name=jornada_dados_ds_plataformas --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'
linha "status da trilha"; bash scripts/status.sh 2>&1 | sed 's/\x1b\[[0-9;]*m//g'
linha "ultimas linhas do log"; docker logs --tail 20 jornada_dados_ds_plataformas_jupyter 2>&1
