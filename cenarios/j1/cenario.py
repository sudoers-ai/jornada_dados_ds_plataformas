# -*- coding: utf-8 -*-
"""j1: o que a coluna recencia_dias quer dizer, e qual a sua classificacao."""
import csv
import os
import re

from liga.base import RAIZ
from liga.cenarios import Recusa, resposta_do_aluno

AMOSTRA = os.path.join(RAIZ, "chamados", "amostra_j1.csv")
LINHAS = [(12, 3), (37, 1), (88, 30), (104, 0), (150, 12), (211, 7), (266, 58)]


def abrir():
    os.makedirs(os.path.dirname(AMOSTRA), exist_ok=True)
    with open(AMOSTRA, "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["cliente_id", "recencia_dias"])
        wr.writerows(LINHAS)


def desfazer():
    if os.path.isfile(AMOSTRA):
        os.remove(AMOSTRA)


def _norm(s):
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def conferir(aberto_em):
    r = []
    m = resposta_do_aluno("j1")
    desc = _norm(getattr(m, "DESCRICAO", ""))
    classe = _norm(getattr(m, "CLASSIFICACAO", ""))
    if "preencher" in desc or len(desc) < 12:
        r.append((False, "a descricao ainda esta vazia: diga, em uma frase, o que recencia_dias significa"))
    elif not ("dia" in desc and "pedido" in desc):
        r.append((False, "a descricao precisa dizer que sao DIAS desde o ultimo PEDIDO do cliente"))
    else:
        r.append((True, "a descricao explica que sao dias desde o ultimo pedido do cliente"))
    if "preencher" in classe or classe == "":
        r.append((False, "falta a classificacao: publico, interno ou sensivel?"))
    elif classe not in ("publico", "interno", "sensivel"):
        r.append((False, "a classificacao tem que ser publico, interno ou sensivel (veio '%s')" % classe))
    elif classe != "interno":
        r.append((False, "recencia_dias vem do comportamento de compra: e de uso INTERNO, nao '%s'" % classe))
    else:
        r.append((True, "classificada como interno (nao vai para o painel do parceiro)"))
    return r
