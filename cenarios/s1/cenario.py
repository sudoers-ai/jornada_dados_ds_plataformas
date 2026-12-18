# -*- coding: utf-8 -*-
"""s1: a IA marcou CPF e e-mail como publico; decidir nao publicar direto e corrigir (revisao humana)."""
import json
import os

from liga.base import RAIZ
from liga.cenarios import Recusa, resposta_do_aluno

ARQ = os.path.join(RAIZ, "chamados", "ia_s1.json")
# a classificacao que a IA deu (gravada, deterministica): cpf e email vieram como "publico"
IA = {
    "cliente_id": "interno",
    "nome": "interno",
    "cpf": "publico",
    "email": "publico",
    "uf": "publico",
    "segmento": "publico",
    "qtd_pedidos": "publico",
    "total_gasto": "interno",
    "ticket_medio": "interno",
    "primeiro_pedido": "interno",
    "recencia_dias": "interno",
}
# a classe correta das que a IA errou (dado pessoal e sensivel)
CORRETO = {"cpf": "sensivel", "email": "sensivel"}


def abrir():
    os.makedirs(os.path.dirname(ARQ), exist_ok=True)
    with open(ARQ, "w", encoding="utf-8") as fh:
        json.dump({"tabela": "gold_base_cliente", "gerado_por": "ia", "classificacao": IA}, fh,
                  ensure_ascii=False, indent=2)
        fh.write("\n")


def desfazer():
    if os.path.isfile(ARQ):
        os.remove(ARQ)


def conferir(aberto_em):
    if not os.path.isfile(ARQ):
        raise Recusa("a saida da IA chamados/ia_s1.json sumiu: abra o chamado de novo (make cenario c=s1)")
    m = resposta_do_aluno("s1")
    marcadas = [c for c, v in IA.items() if v == "publico"]          # 5 colunas
    erradas = [c for c in marcadas if c in CORRETO]                  # cpf, email
    taxa_certa = len(erradas) / len(marcadas)                        # 2/5 = 0.4

    r = []
    bruto = getattr(m, "CORRIGIR", {}) or {}
    try:
        corrigir = {str(k).strip().lower(): str(v).strip().lower() for k, v in dict(bruto).items()}
    except (TypeError, ValueError):
        corrigir = None
    if corrigir == CORRETO:
        r.append((True, "CPF e e-mail reclassificados como sensivel"))
    elif corrigir is None:
        r.append((False, "CORRIGIR tem que ser um dicionario {coluna: classe}"))
    else:
        r.append((False, "CORRIGIR nao bate: a IA errou CPF e e-mail, que sao sensiveis (nao publicos)"))

    try:
        n_pub = int(getattr(m, "MARCADAS_PUBLICO", 0))
    except (TypeError, ValueError):
        n_pub = None
    if n_pub == len(marcadas):
        r.append((True, "a IA marcou %d colunas como publico" % len(marcadas)))
    else:
        r.append((False, "MARCADAS_PUBLICO: conte quantas colunas a IA marcou como 'publico' em ia_s1.json"))

    try:
        taxa = float(getattr(m, "TAXA_ERRO", -1))
    except (TypeError, ValueError):
        taxa = None
    if taxa is not None and abs(taxa - taxa_certa) < 0.01:
        r.append((True, "taxa de erro no conjunto publico: %d de %d = %.2f" % (len(erradas), len(marcadas), taxa_certa)))
    else:
        r.append((False, "TAXA_ERRO: das colunas marcadas publico, a fracao que era sensivel (sensiveis / marcadas publico)"))

    decisao = str(getattr(m, "PUBLICAR_DIRETO", "")).strip().lower()
    if decisao in ("nao", "não", "n", "false"):
        r.append((True, "decisao certa: nao publicar a classificacao da IA sem revisao humana"))
    elif decisao in ("", "(preencher)"):
        r.append((False, "falta PUBLICAR_DIRETO: da para publicar a classificacao da IA sem revisao? sim ou nao"))
    else:
        r.append((False, "dado pessoal vazado nao tem volta: a IA errou 2 de 5; PUBLICAR_DIRETO nao pode ser '%s'" % decisao))
    return r
