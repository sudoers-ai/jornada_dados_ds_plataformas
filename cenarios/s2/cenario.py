# -*- coding: utf-8 -*-
"""s2: escolher o limite de outlier que barra os erros de digitacao sem barrar o pedido grande legitimo."""
import csv
import os

from liga.base import RAIZ
from liga.cenarios import Recusa, resposta_do_aluno

ARQ = os.path.join(RAIZ, "chamados", "valores_s2.csv")
# pedidos legitimos (ate 1.5 milhao, um contrato de atacado) e erros de digitacao (dezenas de milhoes)
LINHAS = [
    [7001, 1200.00], [7002, 34000.00], [7003, 780000.00], [7004, 1500000.00],
    [7005, 9900.00], [7006, 250000.00], [7007, 88000.00],
    [7008, 50000000.00], [7009, 120000000.00], [7010, 75000000.00],
]
MAIOR_LEGITIMO = 1500000.0    # o contrato de atacado de verdade
MENOR_ERRO = 50000000.0       # o menor dos erros de digitacao


def abrir():
    os.makedirs(os.path.dirname(ARQ), exist_ok=True)
    with open(ARQ, "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["pedido_id", "valor"])
        wr.writerows(LINHAS)


def desfazer():
    if os.path.isfile(ARQ):
        os.remove(ARQ)


def conferir(aberto_em):
    if not os.path.isfile(ARQ):
        raise Recusa("os valores chamados/valores_s2.csv sumiram: abra o chamado de novo (make cenario c=s2)")
    m = resposta_do_aluno("s2")
    valores = [v for _, v in LINHAS]

    r = []
    try:
        limite = float(getattr(m, "LIMITE", 0))
    except (TypeError, ValueError):
        limite = 0.0
    if limite <= 0:
        r.append((False, "falta o LIMITE: a partir de qual valor um pedido e tratado como erro?"))
        return r

    if limite <= MAIOR_LEGITIMO:
        r.append((False, "esse limite barra o contrato legitimo de R$ 1.500.000: suba acima do maior pedido de verdade"))
    elif limite > MENOR_ERRO:
        r.append((False, "esse limite deixa passar erro: o menor erro de digitacao e R$ 50.000.000"))
    else:
        r.append((True, "o limite fica no vao entre o maior pedido legitimo e o menor erro"))

    barrados_certo = sum(1 for v in valores if v >= limite)
    bons_barrados_certo = sum(1 for v in valores if v >= limite and v <= MAIOR_LEGITIMO)
    try:
        barrados = int(getattr(m, "BARRADOS", -1))
    except (TypeError, ValueError):
        barrados = None
    if barrados == barrados_certo:
        r.append((True, "o seu limite barra %d pedido(s)" % barrados_certo))
    else:
        r.append((False, "BARRADOS: conte quantos valores ficam maiores ou iguais ao seu LIMITE"))

    try:
        bons = int(getattr(m, "BONS_BARRADOS", -1))
    except (TypeError, ValueError):
        bons = None
    if bons != bons_barrados_certo:
        r.append((False, "BONS_BARRADOS nao bate com o seu limite"))
    elif bons_barrados_certo != 0:
        r.append((False, "o seu limite barra %d pedido(s) legitimo(s): ele nao pode barrar nenhum" % bons_barrados_certo))
    else:
        r.append((True, "nenhum pedido legitimo barrado"))
    return r
