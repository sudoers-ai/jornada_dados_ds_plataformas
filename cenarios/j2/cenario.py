# -*- coding: utf-8 -*-
"""j2: quais colunas podem ir para um parceiro externo (so as publicas)."""
from liga.cenarios import resposta_do_aluno

PUBLICAS = {"uf", "segmento", "qtd_pedidos"}
SENSIVEIS = {"cpf", "email"}
INTERNAS = {"cliente_id", "nome", "total_gasto", "ticket_medio", "primeiro_pedido", "recencia_dias"}


def abrir():
    pass


def desfazer():
    pass


def conferir(aberto_em):
    r = []
    m = resposta_do_aluno("j2")
    escolhidas = set(getattr(m, "PODEM_SAIR", []) or [])
    desconhecidas = escolhidas - (PUBLICAS | SENSIVEIS | INTERNAS)
    vazou = escolhidas & SENSIVEIS
    internas = escolhidas & INTERNAS
    if desconhecidas:
        r.append((False, "coluna que nao existe na base: %s" % ", ".join(sorted(desconhecidas))))
    if vazou:
        r.append((False, "VAZOU dado pessoal (sensivel): %s - nunca mande isso para fora" % ", ".join(sorted(vazou))))
    else:
        r.append((True, "nenhuma coluna sensivel na lista (CPF e e-mail ficaram de fora)"))
    if internas:
        r.append((False, "coluna de uso interno na lista: %s - so as publicas podem sair" % ", ".join(sorted(internas))))
    faltam = PUBLICAS - escolhidas
    if faltam:
        r.append((False, "faltam colunas publicas que poderiam sair: %s" % ", ".join(sorted(faltam))))
    if escolhidas == PUBLICAS:
        r.append((True, "a lista tem exatamente as 3 colunas publicas: uf, segmento, qtd_pedidos"))
    return r
