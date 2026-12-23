# -*- coding: utf-8 -*-
"""
A prova de cada etapa: compara o que VOCE construiu com uma referencia.

    make conferir e=3        (no terminal)
    conferir(3)              (no notebook)
    make conferir            (todas)

A conferencia compara a sua tabela com a impressao digital da referencia
(liga/referencia.json): as colunas, a contagem exata e um resumo (sha256) do
conteudo, linha a linha. Como os dados tem semente fixa, a referencia e sempre a
mesma, em qualquer maquina. A sua tabela nunca e alterada: a conferencia so le.

Enquanto a «Sua vez» do notebook esta em branco, a tabela da etapa nao existe e
a etapa reprova.
"""
import hashlib
import json
import os
import sys

from liga.base import A, C, F, N, R, V, CATALOGO, LAGO, RAIZ, tem, ler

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

NOTEBOOK = {1: "01_as_camadas", 2: "02_primeiro_job_spark", 3: "03_preparar_em_escala",
            4: "04_regras_e_dicionario", 5: "05_ia_descreve_classifica", 6: "06_a_pessoa_revisa"}
REFERENCIA = os.path.join(RAIZ, "liga", "referencia.json")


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


def referencia():
    with open(REFERENCIA, encoding="utf-8") as fh:
        return json.load(fh)


def _canonico(v):
    """Um valor como texto, igual para 2 e 2.0 e para a data e o texto dela."""
    if v is None:
        return "\x00"
    if isinstance(v, bool):
        return str(v)
    if isinstance(v, (int, float)):
        return ("%.6f" % v).rstrip("0").rstrip(".")
    return str(v)


def impressao(df, colunas):
    """(linhas, resumo) do conteudo de df nas colunas pedidas, sem depender da ordem."""
    linhas = sorted("\x1f".join(_canonico(v) for v in r) for r in df.select(*colunas).collect())
    return len(linhas), hashlib.sha256("\x1e".join(linhas).encode("utf-8")).hexdigest()


def resumo(coluna, classe):
    return hashlib.sha256(("%s=%s" % (coluna, classe)).encode("utf-8")).hexdigest()


def _sua_vez(n):
    return "abra notebooks/%s.ipynb, preencha a célula «Sua vez» e rode o notebook até o fim" % NOTEBOOK[n]


def _compara_tabela(rel, tabela, n):
    if not tem(tabela, LAGO):
        rel.erro("%s ainda nao existe" % tabela, _sua_vez(n))
        return
    ref = referencia()["tabelas"][tabela]
    aluno = ler(tabela, LAGO)
    rc = ref["linhas"]
    faltam = [c for c in ref["colunas"] if c not in aluno.columns]
    if faltam:
        rel.erro("%s: faltam colunas: %s" % (tabela, ", ".join(faltam)),
                 "a tabela precisa ter: %s" % ", ".join(ref["colunas"]))
        return
    ac, digest = impressao(aluno, ref["colunas"])
    if ac != rc:
        rel.erro("%s: %s linhas, esperado %s" % (tabela, _fmt(ac), _fmt(rc)),
                 "confira os filtros e as juncoes: uma linha a mais ou a menos muda a conta")
    if tabela in GRAO:
        chave = GRAO[tabela]
        distintos = aluno.select(*chave).distinct().count()
        if distintos != ac:
            rel.erro("%s: a chave (%s) se repete - %s linhas para %s chaves"
                     % (tabela, ", ".join(chave), _fmt(ac), _fmt(distintos)),
                     "uma juncao multiplicou linhas; agregue antes de juntar")
            return
    if ac == rc and digest == ref["sha256"]:
        rel.ok("%s: %s linhas, conteudo igual a referencia" % (tabela, _fmt(ac)))
    elif ac == rc:
        rel.erro("%s: a contagem bate (%s), mas o conteudo difere da referencia" % (tabela, _fmt(ac)),
                 "os valores de alguma coluna nao batem; reveja a regra de cada uma no notebook")


def _le_json(cat, nome):
    caminho_arq = os.path.join(cat, nome)
    if not os.path.isfile(caminho_arq):
        return None
    with open(caminho_arq, encoding="utf-8") as fh:
        return json.load(fh)


def _confere_dicionario(rel):
    dic = _le_json(CATALOGO, "dicionario.json")
    if dic is None:
        rel.erro("catalogo/dicionario.json ainda nao existe", _sua_vez(5))
        return
    colunas = (dic or {}).get("colunas", {})
    esperadas = referencia()["colunas_dicionario"]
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
    if dic is None:
        rel.erro("catalogo/dicionario.json nao existe (faca a etapa 5 antes)")
        return
    obrigatorias = set(referencia()["revisao"])
    achadas = {}
    for col, entrada in dic.get("colunas", {}).items():
        marca = resumo(col, entrada.get("classificacao"))
        if marca in obrigatorias:
            achadas[col] = marca
    faltam = len(obrigatorias) - len(set(achadas.values()))
    if faltam:
        rel.erro("ainda ha %d coluna(s) com a classificacao errada" % faltam,
                 "compare cada classificacao com o que a coluna guarda: dado pessoal nao e publico",
                 _sua_vez(6))
        return
    rel.ok("as colunas que a IA errou (%s) foram corrigidas" % ", ".join(sorted(achadas)))
    if rev is None:
        rel.erro("catalogo/revisao.json nao existe",
                 "a revisao precisa registrar POR QUEM cada correcao foi feita", _sua_vez(6))
        return
    por = {r.get("coluna"): (r.get("revisado_por") or "").strip().lower() for r in rev.get("revisoes", [])}
    sem_autor = [c for c in sorted(achadas) if por.get(c) in (None, "", "ia")]
    if sem_autor:
        rel.erro("a revisao nao diz quem corrigiu: %s" % ", ".join(sem_autor),
                 "cada correcao tem um 'revisado_por' (uma pessoa, nao a IA)")
    else:
        rel.ok("o registro mostra por quem cada correcao foi feita")


def examinar(n):
    """Confere a etapa n e devolve (linhas do relatorio, pendencias)."""
    rel = _Rel()
    nome, tabelas = ETAPAS[n]
    if n == 5:
        _confere_dicionario(rel)
    elif n == 6:
        _confere_revisao(rel)
    else:
        for t in tabelas:
            _compara_tabela(rel, t, n)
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
