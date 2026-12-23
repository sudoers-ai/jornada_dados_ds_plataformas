# -*- coding: utf-8 -*-
"""
Testa a conferencia com tabelas pequenas e inventadas: o que ela tem de aceitar
e o que tem de recusar. Nao usa e nao mostra a resposta de nenhuma etapa, e nao
toca no lago nem no catalogo do aluno.

    python tests/testar_conferencia.py        (dentro do container)
"""
import contextlib
import datetime
import importlib
import io
import json
import os
import shutil
import sys
import tempfile
from decimal import Decimal

import nbformat

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.join(RAIZ, "tests"))

from liga.base import caminho, spark                # noqa: E402

cf = importlib.import_module("liga.conferir")      # "from liga import conferir" traz a funcao
REAL = cf.referencia()


@contextlib.contextmanager
def mundo(ref=None, ia=None):
    """Um lago e um catalogo vazios numa pasta temporaria, com a referencia dada."""
    tmp = tempfile.mkdtemp()
    antes = {k: getattr(cf, k) for k in ("LAGO", "CATALOGO", "referencia", "IA") if hasattr(cf, k)}
    cf.LAGO, cf.CATALOGO = os.path.join(tmp, "lago"), os.path.join(tmp, "catalogo")
    os.makedirs(cf.CATALOGO)
    if ref is not None:
        cf.referencia = lambda: ref
    if ia is not None:
        cf.IA = os.path.join(tmp, "ia.json")
        _json(cf.IA, {"colunas": ia})
    try:
        yield tmp
    finally:
        for k, v in antes.items():
            setattr(cf, k, v)
        shutil.rmtree(tmp, ignore_errors=True)


def _json(arquivo, dado):
    with open(arquivo, "w", encoding="utf-8") as fh:
        json.dump(dado, fh, ensure_ascii=False)


def _grava(tabela, linhas, esquema):
    spark().createDataFrame(linhas, esquema).write.mode("overwrite").parquet(caminho(cf.LAGO, tabela))


def _referencia_de(tabela, fora=()):
    df = spark().read.parquet(caminho(cf.LAGO, tabela))
    linhas, sha = cf.impressao(df, [c for c in df.columns if c not in fora])
    item = {"colunas": df.columns, "linhas": linhas, "sha256": sha}
    if fora:
        item["fora_do_resumo"] = list(fora)
    return {"tabelas": {tabela: item}}


def _pendencias(n, tabela=None):
    if not tabela:
        return cf.examinar(n)[1]
    rel = cf._Rel()
    cf._compara_tabela(rel, tabela, n)
    return rel.pend


BASE = "cliente_id int, qtd_pedidos long, total_gasto double, ticket_medio double"


def test_media_com_outro_arredondamento_passa_e_media_errada_reprova():
    assert REAL["tabelas"]["gold_base_cliente"].get("fora_do_resumo") == ["ticket_medio"]
    with mundo():
        _grava("gold_base_cliente", [(1, 2, 20.25, 10.12), (2, 1, 7.0, 7.0)], BASE)
        ref = _referencia_de("gold_base_cliente", fora=["ticket_medio"])
    for ticket, passa in ((10.13, True), (10.12, True), (11.12, False), (None, False)):
        with mundo(ref):
            _grava("gold_base_cliente", [(1, 2, 20.25, ticket), (2, 1, 7.0, 7.0)], BASE)
            assert (not _pendencias(3, "gold_base_cliente")) == passa, ticket


def test_cliente_sem_pedido_e_media_em_texto_reprovam_sem_parar_a_conferencia():
    texto = BASE.replace("ticket_medio double", "ticket_medio string")
    with mundo():
        _grava("gold_base_cliente", [(1, 2, 20.25, 10.12), (2, 1, 7.0, 7.0)], BASE)
        ref = _referencia_de("gold_base_cliente", fora=["ticket_medio"])
    for linhas, esquema in (([(1, 2, 20.25, 10.12), (2, 1, 7.0, 7.0), (3, 0, 0.0, 0.0)], BASE),
                            ([(1, 2, 20.25, 10.12), (2, 0, 7.0, 7.0)], BASE),
                            ([(1, 2, 20.25, "10,12"), (2, 1, 7.0, "7,00")], texto)):
        with mundo(ref):
            _grava("gold_base_cliente", linhas, esquema)
            assert _pendencias(3, "gold_base_cliente"), linhas


def test_decimal_e_data_a_meia_noite_valem_como_numero_e_data():
    assert cf._canonico(Decimal("2.50")) == cf._canonico(2.5)
    assert cf._canonico(datetime.datetime(2026, 1, 2)) == cf._canonico(datetime.date(2026, 1, 2))
    with mundo():
        _grava("t", [(datetime.date(2026, 1, 2), 2.5)], "d date, v double")
        um = cf.impressao(spark().read.parquet(caminho(cf.LAGO, "t")), ["d", "v"])
        dois = spark().sql("select cast('2026-01-02' as timestamp) d, cast(2.5 as decimal(10,2)) v")
        assert cf.impressao(dois, ["d", "v"]) == um


def test_etapa_1_confere_os_tipos_que_o_enunciado_pede():
    certo = "cliente_id int, data_cadastro date"
    linha = [(1, datetime.date(2026, 1, 2))]
    with mundo():
        _grava("silver_clientes", linha, certo)
        ref = _referencia_de("silver_clientes")
        cf.referencia = lambda: ref                 # mundo() devolve a original
        assert not _pendencias(1, "silver_clientes")
        for esquema, dado in (("cliente_id string, data_cadastro date", [("1", linha[0][1])]),
                              ("cliente_id int, data_cadastro string", [(1, "2026-01-02")])):
            _grava("silver_clientes", dado, esquema)
            assert _pendencias(1, "silver_clientes"), esquema


IA = {"coluna_a": {"descricao": "A.", "classificacao": "publico"},
      "coluna_b": {"descricao": "B.", "classificacao": "interno"},
      "coluna_c": {"descricao": "C.", "classificacao": "publico"}}
INVENTADA = {"tabelas": {}, "colunas_dicionario": list(IA),
             "revisao": [cf.resumo("coluna_c", "sensivel")],
             "revisao_aceita": [cf.resumo("coluna_b", "sensivel")]}


def _base():
    _grava("gold_base_cliente", [(1, "x", 2.0)], "coluna_a int, coluna_b string, coluna_c double")


def _dicionario(**classes):
    tipos = {"coluna_a": "int", "coluna_b": "string", "coluna_c": "double"}
    dic = {"colunas": {c: {"tipo": tipos[c], "descricao": IA[c]["descricao"],
                           "classificacao": classes.get(c, IA[c]["classificacao"])} for c in IA}}
    _json(os.path.join(cf.CATALOGO, "dicionario.json"), dic)
    return dic


def test_etapa_5_confere_tipo_e_conteudo():
    with mundo(INVENTADA, IA):
        _base()
        dic = _dicionario()                    # como a versao anterior do curso gravava
        assert not _pendencias(5)
        _dicionario(coluna_c="sensível")        # depois da revisao, com acento
        assert not _pendencias(5)
        _dicionario(coluna_a="interno")
        assert _pendencias(5)
        for campo, valor in (("tipo", "banana"), ("descricao", "outra coisa")):
            ruim = json.loads(json.dumps(dic))
            ruim["colunas"]["coluna_a"][campo] = valor
            _json(os.path.join(cf.CATALOGO, "dicionario.json"), ruim)
            assert _pendencias(5), campo
        for solta in ("publico", None, ["x"]):
            ruim = json.loads(json.dumps(dic))
            ruim["colunas"]["coluna_a"] = solta
            _json(os.path.join(cf.CATALOGO, "dicionario.json"), ruim)
            assert "precisa ser um dicionario" in _pendencias(5)[0]


def test_etapa_6_recusa_mudanca_no_que_a_ia_acertou():
    with mundo(INVENTADA, IA):
        _json(os.path.join(cf.CATALOGO, "revisao.json"),
              {"revisoes": [{"coluna": "coluna_c", "revisado_por": "equipe de dados"}]})
        for classes, passa in (({"coluna_c": "sensivel"}, True),
                               ({"coluna_c": "Sensível"}, True),
                               ({"coluna_c": "sensivel", "coluna_b": "sensivel"}, True),
                               ({"coluna_c": "sensivel", "coluna_a": "sensivel"}, False),
                               ({"coluna_c": "interno"}, False), ({}, False)):
            _dicionario(**classes)
            assert (not _pendencias(6)) == passa, classes


def test_notebook_antigo_explica_como_pegar_o_novo_sem_perder():
    try:
        exec("from gabarito import construir\nconstruir.construir_etapa(None, None, 1)", {})
    except Exception as e:      # noqa: BLE001
        texto = str(e)
        assert type(e).__name__ == "NotebookAntigo", repr(e)
        assert 0 < texto.index("cp notebooks/01_as_camadas.ipynb") < texto.index("git checkout"), texto
    else:
        raise AssertionError("o notebook antigo nao recebeu o aviso")


def test_sem_a_solucao_o_lago_do_aluno_nao_e_apagado():
    import testar_trilha
    apagou, antes = [], (testar_trilha.limpar, sys.argv, sys.modules.get("liga.gabarito", 0))
    testar_trilha.limpar = lambda: apagou.append(1)
    sys.argv, sys.modules["liga.gabarito"] = ["testar_trilha.py"], None
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            assert testar_trilha.main() == 1
    finally:
        testar_trilha.limpar, sys.argv = antes[0], antes[1]
        del sys.modules["liga.gabarito"]
    assert not apagou, "apagou o lago antes de ver que faltava a solucao"


def test_nome_de_coluna_errado_na_revisao_vira_frase():
    nb = nbformat.read(os.path.join(RAIZ, "notebooks", "06_a_pessoa_revisa.ipynb"), as_version=4)
    celula = next(c.source for c in nb.cells if c.cell_type == "code" and "revisao.json" in c.source
                  and "json.dump" in c.source)
    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        exec(celula, {"os": os, "json": json, "dic": {"colunas": {"coluna_a": {"classificacao": "publico"}}},
                      "correcoes": {"colunaA": "sensivel"}, "revisor": "x"})
    assert "Não existe coluna" in saida.getvalue() and "colunaA" in saida.getvalue()


if __name__ == "__main__":
    falhas = 0
    for nome, teste in sorted(globals().items()):
        if not nome.startswith("test_"):
            continue
        try:
            teste()
            print("✅ %s" % nome)
        except Exception as e:      # noqa: BLE001
            falhas += 1
            print("❌ %s: %s: %s" % (nome, type(e).__name__, str(e).splitlines()[0] if str(e) else ""))
    raise SystemExit(1 if falhas else 0)
