# -*- coding: utf-8 -*-
"""
A prova de cada etapa: compara o que VOCE construiu com uma referencia.

    make conferir e=3        (no terminal)
    conferir(3)              (no notebook)
    make conferir            (todas)

A conferencia constroi a referencia a partir dos MESMOS arquivos de origem,
num lago a parte (dados/lakehouse_ref/), e compara a sua tabela com ela: a
contagem exata e o conteudo, linha a linha. Como os dados tem semente fixa, a
referencia e sempre a mesma - em qualquer maquina. A sua tabela nunca e
alterada: a conferencia so le.
"""
import json
import os
import sys

from liga.base import (A, C, F, N, R, V, CATALOGO, CATALOGO_REF, LAGO, LAGO_REF,
                       spark, tem, ler, caminho)

CLASSES = {"publico", "interno", "sensivel"}

ETAPAS = {
    1: ("As camadas (bronze e silver)",
        ["bronze_clientes", "bronze_pedidos", "bronze_itens",
         "silver_clientes", "silver_pedidos", "silver_itens"]),
    2: ("O primeiro job em Spark", ["gold_vendas_categoria"]),
    3: ("Preparar em escala", ["gold_base_cliente"]),
    4: ("Regras e dicionario", ["gold_lote_aprovado", "gold_lote_reprovado"]),
    5: ("A IA descreve e classifica", ["dicionario"]),
    6: ("A pessoa revisa", ["revisao"]),
}
GRAO = {"silver_clientes": ["cliente_id"], "gold_base_cliente": ["cliente_id"],
        "gold_lote_reprovado": ["pedido_id"]}

_REF_ATE = -1


def _fmt(n):
    return "{:,}".format(n).replace(",", ".")


class _Rel:
    def __init__(self):
        self.linhas, self.pend = [], []

    def ok(self, t):
        self.linhas.append("  %s✅%s %s" % (V, F, t))

    def erro(self, t, *det):
        self.pend.append(t)
        self.linhas.append("  %s❌%s %s" % (R, F, t))
        for d in det:
            self.linhas.append("       %s" % d)


def _referencia_ate(n):
    """Constroi (uma vez) a referencia das etapas 1..n num lago a parte."""
    global _REF_ATE
    from gabarito import construir
    if _REF_ATE < n:
        construir.construir_ate(spark(), LAGO_REF, n)
        _REF_ATE = n


def _compara_tabela(rel, tabela):
    if not tem(tabela, LAGO):
        rel.erro("%s ainda nao existe" % tabela,
                 "ela e construida na etapa que voce esta conferindo (rode o notebook e salve as tabelas)")
        return
    ref = ler(tabela, LAGO_REF)
    aluno = ler(tabela, LAGO)
    rc, ac = ref.count(), aluno.count()
    faltam = [c for c in ref.columns if c not in aluno.columns]
    if faltam:
        rel.erro("%s: faltam colunas: %s" % (tabela, ", ".join(faltam)),
                 "a referencia tem: %s" % ", ".join(ref.columns))
        return
    if ac != rc:
        rel.erro("%s: %s linhas, esperado %s" % (tabela, _fmt(ac), _fmt(rc)),
                 "confira os filtros e as juncoes: uma linha a mais ou a menos muda a conta")
    a = aluno.select(ref.columns)
    dif = a.exceptAll(ref).count() + ref.exceptAll(a).count()
    if tabela in GRAO:
        chave = GRAO[tabela]
        distintos = aluno.select(*chave).distinct().count()
        if distintos != ac:
            rel.erro("%s: a chave (%s) se repete - %s linhas para %s chaves"
                     % (tabela, ", ".join(chave), _fmt(ac), _fmt(distintos)),
                     "uma juncao multiplicou linhas; agregue antes de juntar")
            return
    if ac == rc and dif == 0:
        rel.ok("%s: %s linhas, conteudo igual a referencia" % (tabela, _fmt(ac)))
    elif ac == rc:
        rel.erro("%s: a contagem bate (%s), mas %s linha(s) diferem da referencia"
                 % (tabela, _fmt(ac), _fmt(dif)),
                 "os valores de alguma coluna nao batem; reveja a regra de cada uma no roteiro")


def _le_json(cat, nome):
    caminho_arq = os.path.join(cat, nome)
    if not os.path.isfile(caminho_arq):
        return None
    with open(caminho_arq, encoding="utf-8") as fh:
        return json.load(fh)


def _confere_dicionario(rel):
    ref = _le_json(CATALOGO_REF, "dicionario.json")
    dic = _le_json(CATALOGO, "dicionario.json")
    if dic is None:
        rel.erro("catalogo/dicionario.json ainda nao existe",
                 "ele e gerado na etapa 5 (a IA descreve e classifica cada coluna)")
        return
    colunas = (dic or {}).get("colunas", {})
    esperadas = list(ref["colunas"])
    faltam = [c for c in esperadas if c not in colunas]
    if faltam:
        rel.erro("faltam colunas no dicionario: %s" % ", ".join(faltam),
                 "toda coluna de gold_base_cliente precisa de entrada")
        return
    sem_desc = [c for c in esperadas if not (colunas[c].get("descricao") or "").strip()]
    sem_classe = [c for c in esperadas if colunas[c].get("classificacao") not in CLASSES]
    if sem_desc:
        rel.erro("sem descricao: %s" % ", ".join(sem_desc))
    if sem_classe:
        rel.erro("sem classificacao valida (publico/interno/sensivel): %s" % ", ".join(sem_classe))
    if not sem_desc and not sem_classe:
        rel.ok("as %d colunas tem descricao e classificacao" % len(esperadas))


def _confere_revisao(rel):
    dic = _le_json(CATALOGO, "dicionario.json")
    rev = _le_json(CATALOGO, "revisao.json")
    from gabarito.construir import CORRECOES
    if dic is None:
        rel.erro("catalogo/dicionario.json nao existe (faca a etapa 5 antes)")
        return
    colunas = dic.get("colunas", {})
    erradas = [c for c, esperado in CORRECOES.items()
               if colunas.get(c, {}).get("classificacao") != esperado]
    if erradas:
        rel.erro("ainda classificada errado: %s (o certo e 'sensivel')" % ", ".join(erradas),
                 "a IA marcou dado pessoal como publico; a revisao corrige para sensivel")
    else:
        rel.ok("as colunas que a IA errou (%s) estao como 'sensivel'" % ", ".join(CORRECOES))
    if rev is None:
        rel.erro("catalogo/revisao.json nao existe",
                 "a revisao precisa registrar POR QUEM cada correcao foi feita")
        return
    por = {r.get("coluna"): (r.get("revisado_por") or "").strip().lower() for r in rev.get("revisoes", [])}
    sem_autor = [c for c in CORRECOES if por.get(c) in (None, "", "ia")]
    if sem_autor:
        rel.erro("a revisao nao diz quem corrigiu: %s" % ", ".join(sem_autor),
                 "cada correcao tem um 'revisado_por' (uma pessoa, nao a IA)")
    else:
        rel.ok("o registro mostra por quem cada correcao foi feita")


def examinar(n):
    """Confere a etapa n e devolve (linhas do relatorio, pendencias)."""
    rel = _Rel()
    _referencia_ate(n)
    nome, tabelas = ETAPAS[n]
    if n == 5:
        _confere_dicionario(rel)
    elif n == 6:
        _confere_revisao(rel)
    else:
        for t in tabelas:
            _compara_tabela(rel, t)
    return rel.linhas, rel.pend


def conferiu(n=None, silencioso=True):
    if n in (None, "", "todas"):
        return all(conferiu(e, silencioso) for e in ETAPAS)
    linhas, pend = examinar(int(n))
    if not silencioso:
        print()
        print("%sConferindo a etapa %d - %s%s" % (N, int(n), ETAPAS[int(n)][0], F))
        print("\n".join(linhas))
        print()
        if pend:
            print("%s❌ Ainda nao: %s%s" % (R, pend[0], F))
        else:
            print("%s✅ Etapa %d conferida.%s" % (V, int(n), F))
    return not pend


def conferir(n=None):
    conferiu(n, silencioso=False)


def main(args):
    if not args:
        ok = conferiu("todas", silencioso=False)
        return 0 if ok else 1
    return 0 if conferiu(int(args[0]), silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
