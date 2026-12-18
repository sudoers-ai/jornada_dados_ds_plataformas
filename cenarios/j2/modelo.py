# -*- coding: utf-8 -*-
# Chamado j2 — Renata, de Parcerias, vai mandar uma lista para um parceiro EXTERNO.
# Quais colunas de gold_base_cliente podem sair?
#
# A classificacao revisada de cada coluna (etapa 6):
#   cliente_id      interno
#   nome            interno
#   cpf             sensivel
#   email           sensivel
#   uf              publico
#   segmento        publico
#   qtd_pedidos     publico
#   total_gasto     interno
#   ticket_medio    interno
#   primeiro_pedido interno
#   recencia_dias   interno
#
# Liste em PODEM_SAIR SO as colunas que podem ir para fora. Confira: make conferir c=j2
PODEM_SAIR = []
