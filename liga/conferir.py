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
import datetime
import hashlib
import json
import os
import sys
import unicodedata
from decimal import Decimal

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
IA = os.path.join(RAIZ, "liga", "ia_respostas.json")

# os tipos que o enunciado da etapa 1 pede
TIPOS = {"silver_clientes": {"cliente_id": ("int", "bigint"), "data_cadastro": ("date",)}}
CENTAVO = 0.01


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
    if isinstance(v, (int, float, Decimal)):
        texto = ("%.6f" % v).rstrip("0").rstrip(".")
        return "0" if texto == "-0" else texto
    if isinstance(v, datetime.datetime) and v.time() == datetime.time(0):
        return v.date().isoformat()
    return str(v)


def _coluna(df, nome):
    """A coluna pronta para o resumo: data e hora a meia-noite vale como data."""
    from pyspark.sql import functions as f
    c = f.col(nome)
    if dict(df.dtypes)[nome].startswith("timestamp"):
        return f.when(c == f.date_trunc("day", c), f.date_format(c, "yyyy-MM-dd")).otherwise(c.cast("string")).alias(nome)
    return c


def impressao(df, colunas):
    """(linhas, resumo) do conteudo de df nas colunas pedidas, sem depender da ordem."""
    escolhidas = [_coluna(df, c) for c in colunas]
    linhas = sorted("\x1f".join(_canonico(v) for v in r) for r in df.select(*escolhidas).collect())
    return len(linhas), hashlib.sha256("\x1e".join(linhas).encode("utf-8")).hexdigest()


def resumo(coluna, classe):
    return hashlib.sha256(("%s=%s" % (coluna, classe)).encode("utf-8")).hexdigest()


def _classe(valor):
    """A classificacao sem acento e em minusculas: «sensível» vale como «sensivel»."""
    texto = unicodedata.normalize("NFKD", str(valor or "")).encode("ascii", "ignore").decode("ascii")
    return texto.strip().lower()


def _medias_erradas(df):
    """Quantos clientes tem ticket_medio diferente de total_gasto / qtd_pedidos (1 centavo de folga)."""
    from pyspark.sql import functions as f
    # try_: texto no lugar de numero e cliente sem pedido contam como erro, em vez de parar a conferencia
    numero = lambda c: f.expr("try_cast(%s as double)" % c)                                    # noqa: E731
    conta = f.try_divide(numero("total_gasto"), numero("qtd_pedidos"))
    certo = f.abs(numero("ticket_medio") - conta) <= CENTAVO + 1e-9
    return df.filter(~f.coalesce(certo, f.lit(False))).count()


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
    tipos = dict(aluno.dtypes)
    trocados = ["%s (%s)" % (c, tipos[c]) for c, aceitos in TIPOS.get(tabela, {}).items() if tipos[c] not in aceitos]
    if trocados:
        rel.erro("%s: coluna com o tipo errado: %s" % (tabela, ", ".join(trocados)),
                 "o enunciado pede cliente_id como número inteiro e data_cadastro como data")
    fora = ref.get("fora_do_resumo", [])      # medias: conferidas a parte, por causa do arredondamento
    ac, digest = impressao(aluno, [c for c in ref["colunas"] if c not in fora])
    medias = _medias_erradas(aluno) if "ticket_medio" in fora and ac == rc else 0
    if medias:
        rel.erro("%s: ticket_medio não confere em %s cliente(s)" % (tabela, _fmt(medias)),
                 "é a média do valor dos pedidos de cada cliente, com 2 casas")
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


def _ia():
    with open(IA, encoding="utf-8") as fh:
        return json.load(fh)["colunas"]


def _colunas_do_dicionario(rel):
    """As entradas do dicionario do aluno, ou None (com o motivo no relatorio)."""
    dic = _le_json(CATALOGO, "dicionario.json")
    colunas = dic.get("colunas") if isinstance(dic, dict) else None
    if not isinstance(colunas, dict):
        rel.erro("catalogo/dicionario.json nao tem o dicionario de colunas", _sua_vez(5))
        return None
    soltas = sorted(c for c, e in colunas.items() if not isinstance(e, dict))
    if soltas:
        rel.erro("a entrada de %s precisa ser um dicionario com tipo, descricao e classificacao"
                 % ", ".join(soltas), _sua_vez(5))
        return None
    return colunas


def _confere_dicionario(rel):
    if _le_json(CATALOGO, "dicionario.json") is None:
        rel.erro("catalogo/dicionario.json ainda nao existe", _sua_vez(5))
        return
    colunas = _colunas_do_dicionario(rel)
    if colunas is None:
        return
    esperadas = referencia()["colunas_dicionario"]
    faltam = [c for c in esperadas if c not in colunas]
    if faltam:
        rel.erro("faltam colunas no dicionario: %s" % ", ".join(faltam),
                 "toda coluna de gold_base_cliente precisa de entrada")
        return
    sobram = sorted(c for c in colunas if c not in esperadas)
    if sobram:
        rel.erro("o dicionario tem coluna que a tabela nao tem: %s" % ", ".join(sobram),
                 "use os nomes das colunas de gold_base_cliente")
        return
    if not tem("gold_base_cliente", LAGO):
        rel.erro("gold_base_cliente ainda nao existe", "o tipo de cada coluna vem dela: faça a etapa 3")
        return
    tipos = dict(ler("gold_base_cliente", LAGO).dtypes)
    ia = _ia()
    aceitas = set(referencia()["revisao"]) | set(referencia()["revisao_aceita"])
    sem_desc = [c for c in esperadas if not str(colunas[c].get("descricao") or "").strip()]
    sem_classe = [c for c in esperadas if _classe(colunas[c].get("classificacao")) not in CLASSES]
    tipo_errado = [c for c in esperadas if str(colunas[c].get("tipo") or "").strip().lower() != tipos.get(c)]
    outra_desc = [c for c in esperadas if c not in sem_desc
                  and str(colunas[c]["descricao"]).strip() != ia[c]["descricao"]]
    outra_classe = [c for c in esperadas if c not in sem_classe
                    and _classe(colunas[c]["classificacao"]) != ia[c]["classificacao"]
                    and resumo(c, _classe(colunas[c]["classificacao"])) not in aceitas]
    if sem_desc:
        rel.erro("sem descricao: %s" % ", ".join(sem_desc))
    if sem_classe:
        rel.erro("sem classificacao valida (publico/interno/sensivel): %s" % ", ".join(sem_classe))
    if tipo_errado:
        rel.erro("o tipo nao e o da tabela em: %s" % ", ".join(tipo_errado),
                 "o tipo de cada coluna esta em base.dtypes")
    if outra_desc:
        rel.erro("a descricao nao e a que a IA deu em: %s" % ", ".join(outra_desc),
                 "o dicionario junta o tipo da tabela com o que a IA respondeu")
    if outra_classe:
        rel.erro("a classificacao nao confere em: %s" % ", ".join(outra_classe),
                 "rode de novo o notebook 5 e, depois, o 6 com as suas correcoes")
    if not rel.pend:
        rel.ok("as %d colunas tem tipo, descricao e classificacao" % len(esperadas))


def _confere_revisao(rel):
    rev = _le_json(CATALOGO, "revisao.json")
    if _le_json(CATALOGO, "dicionario.json") is None:
        rel.erro("catalogo/dicionario.json nao existe (faca a etapa 5 antes)")
        return
    colunas = _colunas_do_dicionario(rel)
    if colunas is None:
        return
    ia = _ia()
    obrigatorias = set(referencia()["revisao"])
    aceitas = set(referencia()["revisao_aceita"])
    achadas, mudadas = {}, []
    for col in referencia()["colunas_dicionario"]:
        classe = _classe(colunas.get(col, {}).get("classificacao"))
        marca = resumo(col, classe)
        if marca in obrigatorias:
            achadas[col] = marca
        elif classe != ia[col]["classificacao"] and marca not in aceitas:
            mudadas.append(col)
    if mudadas:
        rel.erro("a classificacao nao confere em: %s" % ", ".join(mudadas),
                 "corrija so o que a IA errou; para desfazer, rode o notebook 5 de novo e depois o 6")
    faltam = len(obrigatorias) - len(set(achadas.values()))
    if faltam:
        rel.erro("ainda ha %d coluna(s) com a classificacao errada" % faltam,
                 "compare cada classificacao com o que a coluna guarda: dado pessoal nao e publico",
                 _sua_vez(6))
    if rel.pend:
        return
    rel.ok("as colunas que a IA errou (%s) foram corrigidas" % ", ".join(sorted(achadas)))
    if rev is None:
        rel.erro("catalogo/revisao.json nao existe",
                 "a revisao precisa registrar POR QUEM cada correcao foi feita", _sua_vez(6))
        return
    lista = rev.get("revisoes") if isinstance(rev, dict) else None
    por = {r.get("coluna"): str(r.get("revisado_por") or "").strip().lower()
           for r in (lista if isinstance(lista, list) else []) if isinstance(r, dict)}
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
