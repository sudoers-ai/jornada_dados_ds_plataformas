# -*- coding: utf-8 -*-
# Chamado p2 — o total gasto por cliente veio inflado. Alguém juntou pedidos com
# itens e somou o valor do pedido uma vez por item. Diagnostique e dê o total certo.
#
# Os dados estão em chamados/pedidos_p2.csv e chamados/itens_p2.csv.
# Confira:  make conferir c=p2

# Os cliente_id cujo total ficou MAIOR que o verdadeiro (uma lista de números):
INFLADOS = []

# O total correto de cada cliente: {cliente_id: total}
TOTAL_CORRETO = {}

# Por que o total inflou? (escreva uma frase; cite a tabela que multiplicou)
CAUSA = "(preencher)"
