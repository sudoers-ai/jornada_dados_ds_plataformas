#!/usr/bin/env bash
# make limpar - apaga o container e a imagem DESTE projeto (o trabalho na pasta fica).
set -uo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; R="\033[91m"; N="\033[1m"; F="\033[0m"
echo; echo -e "${N}Vai ser parado e removido:${F} o container e a rede deste projeto."
echo "  O seu trabalho (notebooks, dados/, catalogo/) continua na pasta."
echo "  So quer encerrar? Use make derruba."
echo
if [ "${SIM:-}" != "1" ]; then
  read -r -p "  Para confirmar, digite APAGAR: " r
  [ "$r" = "APAGAR" ] || { echo "  Nada foi apagado."; echo; exit 0; }
fi
docker compose down --rmi local || { echo -e "  ${R}❌${F} o Docker nao conseguiu remover tudo."; exit 1; }
echo; echo -e "  ${V}✅${F} ambiente removido. Para recomecar: make subir"; echo
