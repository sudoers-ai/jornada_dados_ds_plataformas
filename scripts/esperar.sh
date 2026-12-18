#!/usr/bin/env bash
# Espera o container ficar saudavel antes de rodar comandos.
set -uo pipefail
V="\033[92m"; A="\033[93m"; R="\033[91m"; C="\033[90m"; F="\033[0m"
ALVO=jornada_dados_ds_plataformas_jupyter
LIMITE=300
estado() { docker inspect -f '{{if .State.Health}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}' "$1" 2>/dev/null || echo ausente; }
inicio=$(date +%s)
while true; do
  e=$(estado "$ALVO")
  if [ "$e" = "healthy" ]; then break; fi
  if [ "$e" = "ausente" ]; then echo -e "  ${R}❌${F} o container $ALVO nao existe. Rode: make subir"; exit 1; fi
  if [ $(( $(date +%s) - inicio )) -ge "$LIMITE" ]; then
    echo -e "\n  ${R}❌${F} $ALVO nao ficou pronto em ${LIMITE}s (estado: $e)."
    echo "     veja o motivo: docker logs $ALVO | tail -30"; exit 1
  fi
  echo -ne "\r  ${A}⏳${F} esperando o JupyterLab ... ${C}$(( $(date +%s) - inicio ))s${F}   "
  sleep 2
done
