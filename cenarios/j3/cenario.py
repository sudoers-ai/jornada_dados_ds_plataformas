# -*- coding: utf-8 -*-
"""j3: a validacao do lote nao pega valor negativo (falta a regra do valor positivo)."""
import csv
import os

from liga.base import RAIZ
from liga.cenarios import Recusa, resposta_do_aluno

LOTE = os.path.join(RAIZ, "chamados", "lote_j3.csv")
# 8 bons + 4 ruins: 1 status fora, 1 canal fora, 2 com valor <= 0 (o que o modelo deixa passar)
DADOS = [
    ["pedido_id", "cliente_id", "valor", "status", "canal"],
    [5001, 12, 150.0, "concluido", "site"],
    [5002, 33, 2200.5, "concluido", "app"],
    [5003, 7, 89.9, "cancelado", "loja"],
    [5004, 54, 410.0, "concluido", "site"],
    [5005, 61, 999.99, "concluido", "app"],
    [5006, 88, 45.0, "cancelado", "site"],
    [5007, 90, 1299.0, "concluido", "loja"],
    [5008, 101, 32.5, "concluido", "app"],
    [5009, 15, 300.0, "pendente", "site"],       # status fora do dominio
    [5010, 22, 120.0, "concluido", "telefone"],  # canal fora do dominio
    [5011, 44, -80.0, "concluido", "site"],      # valor negativo (o defeito do chamado)
    [5012, 70, 0.0, "concluido", "app"],         # valor zero
]


def abrir():
    os.makedirs(os.path.dirname(LOTE), exist_ok=True)
    with open(LOTE, "w", newline="", encoding="utf-8") as fh:
        csv.writer(fh).writerows(DADOS)


def desfazer():
    if os.path.isfile(LOTE):
        os.remove(LOTE)


def conferir(aberto_em):
    if not os.path.isfile(LOTE):
        raise Recusa("o lote chamados/lote_j3.csv sumiu: abra o chamado de novo (make cenario c=j3)")
    m = resposta_do_aluno("j3")
    if not hasattr(m, "valido"):
        return [(False, "o chamados/j3.py precisa ter a funcao valido(p)")]
    with open(LOTE, encoding="utf-8") as fh:
        linhas = list(csv.DictReader(fh))
    for p in linhas:
        p["valor"] = float(p["valor"])
    aceitos = [p for p in linhas if m.valido(p)]
    rejeitados = [p for p in linhas if not m.valido(p)]
    r = []
    passou_ruim = [p for p in aceitos if p["valor"] <= 0]
    if passou_ruim:
        r.append((False, "%d pedido(s) com valor <= 0 ainda passam: falta a regra do valor positivo"
                  % len(passou_ruim)))
    else:
        r.append((True, "nenhum pedido com valor <= 0 passa"))
    if len(aceitos) != 8 or len(rejeitados) != 4:
        r.append((False, "o número de aprovados e barrados ainda não está certo: você teve %d e %d "
                  "(não recuse os pedidos bons)" % (len(aceitos), len(rejeitados))))
    else:
        r.append((True, "8 pedidos bons aprovados e 4 defeitos barrados"))
    return r
