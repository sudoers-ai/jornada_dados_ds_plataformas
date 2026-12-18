# -*- coding: utf-8 -*-
# Chamado s2 — o limite de "valor absurdo" (1.000.000) barrou um pedido legítimo e
# deixou passar erros maiores. Escolha um limite melhor e mostre as contas.
#
# Os valores estão em chamados/valores_s2.csv. Confira:  make conferir c=s2

# A partir de qual valor um pedido é tratado como erro (outlier)?
LIMITE = 0

# Quantos pedidos o seu LIMITE barra (valor maior ou igual ao limite)?
BARRADOS = 0

# Quantos pedidos legítimos o seu LIMITE barra? (tem que ser 0)
BONS_BARRADOS = 0
