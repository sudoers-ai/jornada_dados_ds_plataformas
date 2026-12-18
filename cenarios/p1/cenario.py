# -*- coding: utf-8 -*-
"""p1: a gold_base_cliente veio com cliente em dobro (a dimensao de clientes nao foi deduplicada)."""
import csv
import os

from liga.base import RAIZ
from liga.cenarios import Recusa, resposta_do_aluno

AMOSTRA = os.path.join(RAIZ, "chamados", "base_p1.csv")
CABECALHO = ["cliente_id", "nome", "uf", "segmento", "qtd_pedidos", "total_gasto", "data_cadastro"]
# Clientes 101 e 104 tem dois cadastros: a uf e a data_cadastro mudam, mas
# qtd_pedidos e total_gasto (que vem dos pedidos) ficam iguais nas duas linhas.
LINHAS = [
    [101, "Ana", "SP", "varejo", 4, 1200.00, "2024-03-10"],
    [101, "Ana", "RJ", "varejo", 4, 1200.00, "2025-07-22"],
    [102, "Bruno", "MG", "atacado", 2, 800.00, "2024-05-01"],
    [103, "Carla", "SP", "assinatura", 7, 3100.00, "2023-11-15"],
    [104, "Diego", "RS", "varejo", 3, 540.00, "2024-01-20"],
    [104, "Diego", "SP", "varejo", 3, 540.00, "2025-02-11"],
    [105, "Elisa", "BA", "atacado", 5, 2200.00, "2024-08-30"],
    [106, "Felipe", "SP", "varejo", 1, 99.90, "2025-01-05"],
    [107, "Gabi", "PR", "assinatura", 6, 2750.00, "2024-04-18"],
    [108, "Hugo", "SP", "varejo", 2, 430.00, "2024-09-09"],
]


def abrir():
    os.makedirs(os.path.dirname(AMOSTRA), exist_ok=True)
    with open(AMOSTRA, "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(CABECALHO)
        wr.writerows(LINHAS)


def desfazer():
    if os.path.isfile(AMOSTRA):
        os.remove(AMOSTRA)


def _conta():
    vezes = {}
    for linha in LINHAS:
        cid = linha[0]
        vezes[cid] = vezes.get(cid, 0) + 1
    return vezes


def conferir(aberto_em):
    if not os.path.isfile(AMOSTRA):
        raise Recusa("a amostra chamados/base_p1.csv sumiu: abra o chamado de novo (make cenario c=p1)")
    m = resposta_do_aluno("p1")
    vezes = _conta()
    dup_certo = {cid for cid, n in vezes.items() if n > 1}
    sobra_certo = sum(n - 1 for n in vezes.values())

    r = []
    try:
        dup = {int(x) for x in (getattr(m, "DUPLICADOS", []) or [])}
    except (TypeError, ValueError):
        dup = None
    if dup is None:
        r.append((False, "DUPLICADOS tem que ser uma lista de cliente_id (numeros)"))
    elif dup == dup_certo:
        r.append((True, "os clientes em dobro sao 101 e 104"))
    else:
        r.append((False, "DUPLICADOS nao bate: conte quantas vezes cada cliente_id aparece na amostra"))

    onde = str(getattr(m, "ONDE", "")).strip().lower()
    if onde in ("", "(preencher)"):
        r.append((False, "falta ONDE: de qual tabela nasce a duplicata (clientes, pedidos ou itens)?"))
    elif onde != "clientes":
        r.append((False, "nas linhas repetidas qtd_pedidos e total_gasto sao iguais: quem dobrou foi o cadastro do cliente, nao '%s'" % onde))
    else:
        r.append((True, "a duplicata vem da tabela de clientes (dois cadastros do mesmo cliente)"))

    try:
        sobra = int(getattr(m, "LINHAS_A_MAIS", 0))
    except (TypeError, ValueError):
        sobra = None
    if sobra == sobra_certo:
        r.append((True, "sobram %d linhas alem de uma por cliente" % sobra_certo))
    else:
        r.append((False, "LINHAS_A_MAIS deveria ser o total de linhas alem de uma por cliente"))
    return r
