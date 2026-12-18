# -*- coding: utf-8 -*-
"""s3: decidir materializar a gold ou calcular na hora, comparando o custo de um dia."""
import csv
import os

from liga.base import RAIZ
from liga.cenarios import Recusa, resposta_do_aluno

ARQ = os.path.join(RAIZ, "chamados", "custos_s3.csv")
PARAMS = [
    ["leituras_dia", 40],
    ["custo_calculo_s", 90],
    ["custo_leitura_pronta_s", 2],
    ["custo_refresh_s", 90],
]


def abrir():
    os.makedirs(os.path.dirname(ARQ), exist_ok=True)
    with open(ARQ, "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["parametro", "valor"])
        wr.writerows(PARAMS)


def desfazer():
    if os.path.isfile(ARQ):
        os.remove(ARQ)


def conferir(aberto_em):
    if not os.path.isfile(ARQ):
        raise Recusa("os numeros chamados/custos_s3.csv sumiram: abra o chamado de novo (make cenario c=s3)")
    p = dict(PARAMS)
    na_hora = p["leituras_dia"] * p["custo_calculo_s"]                       # 40 * 90 = 3600
    materializar = p["custo_refresh_s"] + p["leituras_dia"] * p["custo_leitura_pronta_s"]  # 90 + 80 = 170
    m = resposta_do_aluno("s3")

    r = []
    try:
        c_hora = float(getattr(m, "CUSTO_CALCULAR_NA_HORA", -1))
    except (TypeError, ValueError):
        c_hora = None
    if c_hora == na_hora:
        r.append((True, "calcular na hora custa %d s/dia (40 consultas x 90 s)" % na_hora))
    else:
        r.append((False, "CUSTO_CALCULAR_NA_HORA: cada consulta paga o calculo (leituras_dia x custo_calculo_s)"))

    try:
        c_mat = float(getattr(m, "CUSTO_MATERIALIZAR", -1))
    except (TypeError, ValueError):
        c_mat = None
    if c_mat == materializar:
        r.append((True, "materializar custa %d s/dia (1 refresh de 90 s + 40 leituras de 2 s)" % materializar))
    else:
        r.append((False, "CUSTO_MATERIALIZAR: um refresh por dia mais as leituras baratas (custo_refresh_s + leituras_dia x custo_leitura_pronta_s)"))

    decisao = str(getattr(m, "DECISAO", "")).strip().lower()
    melhor = "materializar" if materializar < na_hora else "na_hora"
    if decisao in ("", "(preencher)"):
        r.append((False, "falta a DECISAO: materializar ou na_hora?"))
    elif decisao.replace(" ", "_") == melhor:
        r.append((True, "decisao certa: materializar (170 s/dia contra 3600 s/dia)"))
    else:
        r.append((False, "a opcao mais barata e materializar: 170 s/dia contra 3600 s/dia"))
    return r
