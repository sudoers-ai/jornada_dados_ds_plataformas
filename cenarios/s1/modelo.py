# -*- coding: utf-8 -*-
# Chamado s1 — a IA classificou as colunas e marcou CPF e e-mail como "publico".
# Decida: dá para publicar a classificação da IA direto? Corrija o que ela errou e
# meça o tamanho do erro.
#
# A classificação da IA está em chamados/ia_s1.json. Confira:  make conferir c=s1

# As colunas que a IA errou, com a classe certa: {coluna: "sensivel"/"interno"/"publico"}
CORRIGIR = {}

# Quantas colunas a IA marcou como "publico"?
MARCADAS_PUBLICO = 0

# Dessas marcadas "publico", qual a fração que era, na verdade, sensível? (0 a 1)
TAXA_ERRO = 0.0

# Dá para publicar a classificação da IA sem revisão humana? "sim" ou "nao"
PUBLICAR_DIRETO = "(preencher)"
