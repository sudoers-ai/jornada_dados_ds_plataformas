# -*- coding: utf-8 -*-
"""p2: o total por cliente inflou porque a juncao com itens repetiu o valor do pedido."""
import csv
import os

from liga.base import RAIZ
from liga.cenarios import Recusa, resposta_do_aluno

PEDIDOS = os.path.join(RAIZ, "chamados", "pedidos_p2.csv")
ITENS = os.path.join(RAIZ, "chamados", "itens_p2.csv")
# um valor por pedido
LINHAS_PEDIDOS = [
    [9001, 1, 100.00],
    [9002, 1, 200.00],
    [9003, 2, 50.00],
    [9004, 3, 300.00],
    [9005, 3, 150.00],
]
# os itens de cada pedido (pedidos com mais de um item sao os que inflam)
LINHAS_ITENS = [
    [9001, "teclado"],
    [9001, "mouse"],
    [9002, "monitor"],
    [9003, "cadeira"],
    [9004, "notebook"],
    [9004, "mochila"],
    [9004, "fone"],
    [9005, "webcam"],
]


def abrir():
    os.makedirs(os.path.dirname(PEDIDOS), exist_ok=True)
    with open(PEDIDOS, "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["pedido_id", "cliente_id", "valor_pedido"])
        wr.writerows(LINHAS_PEDIDOS)
    with open(ITENS, "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["pedido_id", "item"])
        wr.writerows(LINHAS_ITENS)


def desfazer():
    for p in (PEDIDOS, ITENS):
        if os.path.isfile(p):
            os.remove(p)


def _correto():
    total = {}
    for _, cid, valor in LINHAS_PEDIDOS:
        total[cid] = round(total.get(cid, 0.0) + valor, 2)
    return total


def _inflado():
    n_itens = {}
    for ped, _ in LINHAS_ITENS:
        n_itens[ped] = n_itens.get(ped, 0) + 1
    total = {}
    for ped, cid, valor in LINHAS_PEDIDOS:
        total[cid] = round(total.get(cid, 0.0) + valor * n_itens.get(ped, 1), 2)
    return total


def conferir(aberto_em):
    if not (os.path.isfile(PEDIDOS) and os.path.isfile(ITENS)):
        raise Recusa("os dados do p2 sumiram de chamados/: abra o chamado de novo (make cenario c=p2)")
    m = resposta_do_aluno("p2")
    correto = _correto()
    inflado = _inflado()
    inflados_certo = {cid for cid in correto if inflado[cid] > correto[cid]}

    r = []
    try:
        inflados = {int(x) for x in (getattr(m, "INFLADOS", []) or [])}
    except (TypeError, ValueError):
        inflados = None
    if inflados is None:
        r.append((False, "INFLADOS tem que ser uma lista de cliente_id (numeros)"))
    elif inflados == inflados_certo:
        r.append((True, "os totais inflados sao dos clientes 1 e 3 (os que tem pedido com mais de um item)"))
    else:
        r.append((False, "INFLADOS nao bate: inflou quem tem pedido com mais de um item"))

    bruto = getattr(m, "TOTAL_CORRETO", {}) or {}
    try:
        dado = {int(k): round(float(v), 2) for k, v in dict(bruto).items()}
    except (TypeError, ValueError):
        dado = None
    if dado is None:
        r.append((False, "TOTAL_CORRETO tem que ser um dicionario {cliente_id: total}"))
    elif dado == correto:
        r.append((True, "o total correto por cliente: 1=300.0, 2=50.0, 3=450.0"))
    else:
        r.append((False, "TOTAL_CORRETO nao bate: some o valor de cada pedido uma vez so (sem passar pelos itens)"))

    causa = str(getattr(m, "CAUSA", "")).strip().lower()
    if causa in ("", "(preencher)") or len(causa) < 12:
        r.append((False, "falta a CAUSA: por que o total inflou?"))
    elif "iten" not in causa:
        r.append((False, "a CAUSA precisa dizer que a juncao com os ITENS repetiu o valor do pedido"))
    else:
        r.append((True, "a causa: a juncao com itens repetiu o valor do pedido, uma vez por item"))
    return r
