#!/usr/bin/env bash
# Gera os dados de origem (semente fixa). Com --limpar, apaga tambem o seu lago.
set -euo pipefail
cd "$(dirname "$0")/.."
if [ "${1:-}" = "--limpar" ]; then
  rm -rf dados/lakehouse dados/lakehouse_ref dados/catalogo_ref catalogo chamados .cenarios.json
  echo "  lago e catalogo apagados."
fi
python -m gerador.extensao_plataformas
echo "  dados de origem prontos em dados/origem/ (bronze: os CSV crus)."
