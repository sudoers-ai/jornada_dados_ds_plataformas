# -*- coding: utf-8 -*-
# Chamado j3 — Diego, da Engenharia: um pedido com valor negativo passou pela
# validacao. A funcao abaixo decide se um pedido entra no lote. FALTA uma regra.
# Conserte e confira:  make conferir c=j3


def valido(p):
    # p: dict com pedido_id, cliente_id, valor (float), status, canal
    if p["status"] not in ("concluido", "cancelado"):
        return False
    if p["canal"] not in ("site", "app", "loja"):
        return False
    # FALTA: o valor do pedido tem que ser positivo
    return True
