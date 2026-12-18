#!/usr/bin/env bash
# Confere o terreno ANTES de subir: Docker, Compose v2, a porta e a memoria.
set -uo pipefail
V="\033[92m"; A="\033[93m"; R="\033[91m"; N="\033[1m"; F="\033[0m"
[ -f .env ] && set -a && . ./.env && set +a
PORTA_JUPYTER="${PORTA_JUPYTER:-9388}"
erros=0
ok()    { echo -e "  ${V}✅${F} $1"; }
aviso() { echo -e "  ${A}⚠️ ${F} $1"; }
erro()  { echo -e "  ${R}❌${F} $1"; erros=$((erros + 1)); }
echo; echo -e "${N}Conferindo o ambiente${F}"; echo
if ! command -v docker >/dev/null 2>&1; then erro "Docker nao encontrado. Instale: https://docs.docker.com/get-docker/"; echo; exit 1; fi
if ! docker info >/dev/null 2>&1; then erro "O Docker esta instalado, mas nao responde. Ele esta aberto?"; echo; exit 1; fi
ok "Docker respondendo"
if docker compose version >/dev/null 2>&1; then ok "Docker Compose v2"; else erro "Falta o Docker Compose v2 (o comando e 'docker compose', com espaco)."; fi
if command -v ss >/dev/null 2>&1 && ss -ltn 2>/dev/null | awk '{print $4}' | grep -qE "[:.]${PORTA_JUPYTER}\$"; then
  if docker ps --format '{{.Names}}' | grep -qx jornada_dados_ds_plataformas_jupyter; then
    ok "porta $PORTA_JUPYTER em uso pelo proprio JupyterLab - ja esta no ar"
  else
    erro "porta $PORTA_JUPYTER ocupada por outro programa. Abra .env e troque PORTA_JUPYTER (ex.: $((PORTA_JUPYTER + 1)))."
  fi
else
  ok "porta $PORTA_JUPYTER livre"
fi
mem_gb=$(( $(docker info --format '{{.MemTotal}}' 2>/dev/null || echo 0) / 1024 / 1024 / 1024 ))
if [ "$mem_gb" -ge 4 ]; then ok "memoria para o Docker: ${mem_gb} GB"
elif [ "$mem_gb" -ge 2 ]; then aviso "memoria para o Docker: ${mem_gb} GB. O Spark cabe, mas feche programas pesados."
else aviso "memoria para o Docker abaixo de 2 GB. O Spark precisa de ao menos 2 GB."; fi
echo
if [ "$erros" -gt 0 ]; then echo -e "${R}${erros} problema(s) acima.${F} Corrija e rode ${N}make verificar${F} de novo."; echo; exit 1; fi
echo -e "${V}Tudo certo.${F} Proximo passo: ${N}make subir${F}"; echo
