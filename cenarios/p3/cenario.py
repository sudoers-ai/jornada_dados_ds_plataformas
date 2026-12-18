# -*- coding: utf-8 -*-
"""p3: o dicionario de dados saiu de sincronia com a base (uma coluna nova sem descricao, uma antiga sobrando)."""
import json
import os

from liga.base import RAIZ
from liga.cenarios import Recusa, resposta_do_aluno

COLUNAS = os.path.join(RAIZ, "chamados", "colunas_base_p3.txt")
DICIONARIO = os.path.join(RAIZ, "chamados", "dicionario_p3.json")

# as colunas que a base tem hoje
BASE = ["cliente_id", "nome", "cpf", "email", "uf", "segmento",
        "qtd_pedidos", "total_gasto", "ticket_medio", "primeiro_pedido", "recencia_dias"]
# o dicionario esqueceu recencia_dias (coluna nova) e ainda descreve cidade (saiu na gold)
DIC = ["cliente_id", "nome", "cpf", "email", "uf", "segmento",
       "qtd_pedidos", "total_gasto", "ticket_medio", "primeiro_pedido", "cidade"]


def abrir():
    os.makedirs(os.path.dirname(COLUNAS), exist_ok=True)
    with open(COLUNAS, "w", encoding="utf-8") as fh:
        fh.write("\n".join(BASE) + "\n")
    dic = {"tabela": "gold_base_cliente", "colunas": {c: {"descricao": "..."} for c in DIC}}
    with open(DICIONARIO, "w", encoding="utf-8") as fh:
        json.dump(dic, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def desfazer():
    for p in (COLUNAS, DICIONARIO):
        if os.path.isfile(p):
            os.remove(p)


def conferir(aberto_em):
    if not (os.path.isfile(COLUNAS) and os.path.isfile(DICIONARIO)):
        raise Recusa("os dados do p3 sumiram de chamados/: abra o chamado de novo (make cenario c=p3)")
    m = resposta_do_aluno("p3")
    sem_certo = set(BASE) - set(DIC)
    sobra_certo = set(DIC) - set(BASE)

    r = []
    try:
        sem = {str(x).strip().lower() for x in (getattr(m, "SEM_DESCRICAO", []) or [])}
    except TypeError:
        sem = None
    if sem is None:
        r.append((False, "SEM_DESCRICAO tem que ser uma lista de nomes de coluna"))
    elif sem == sem_certo:
        r.append((True, "coluna na base sem descricao: recencia_dias"))
    else:
        r.append((False, "SEM_DESCRICAO nao bate: qual coluna esta na base e fora do dicionario?"))

    try:
        sobra = {str(x).strip().lower() for x in (getattr(m, "SOBRANDO", []) or [])}
    except TypeError:
        sobra = None
    if sobra is None:
        r.append((False, "SOBRANDO tem que ser uma lista de nomes de coluna"))
    elif sobra == sobra_certo:
        r.append((True, "coluna no dicionario que nao existe mais na base: cidade"))
    else:
        r.append((False, "SOBRANDO nao bate: qual coluna esta no dicionario e fora da base?"))
    return r
