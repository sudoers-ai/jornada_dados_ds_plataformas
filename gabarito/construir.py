# -*- coding: utf-8 -*-
"""
A RESPOSTA pronta de cada etapa, em Apache Spark. Uma funcao por etapa, cada
uma escrevendo no "lago" (um diretorio Parquet por tabela).

E a unica fonte da verdade: os notebooks da trilha trazem o mesmo codigo (o
make testar-trilha roda os notebooks e confere), o make gabarito roda estas
funcoes no lago do aluno e a conferencia as roda num lago a parte (a
referencia). Como tudo sai dos mesmos arquivos de origem, os numeros batem.

    make gabarito e=3      roda construir_etapa(spark, LAGO, 3)
"""
import json
import os

from pyspark.sql import functions as f
from pyspark.sql.types import IntegerType
from pyspark.sql.window import Window

from liga.base import ORIGEM, LOTE, CATALOGO, LAGO, RAIZ, caminho


def _cat(raiz):
    """A pasta do catalogo: a do aluno, ou a da referencia (um lago a parte)."""
    if os.path.abspath(raiz) == os.path.abspath(LAGO):
        return CATALOGO
    return os.path.join(RAIZ, "dados", "catalogo_ref")

HOJE = "2026-09-01"
STATUS_VALIDOS = ["concluido", "cancelado"]
CANAIS_VALIDOS = ["site", "app", "loja"]


def _grava(df, raiz, tabela):
    df.write.mode("overwrite").parquet(caminho(raiz, tabela))


# ---------------------------------------------------------------- etapa 1
def bronze(spark, raiz):
    """Ingere os CSV crus COMO VIERAM (tudo texto), com a marca de ingestao."""
    for nome, arquivo in (("bronze_clientes", "clientes.csv"),
                          ("bronze_pedidos", "pedidos.csv"),
                          ("bronze_itens", "itens.csv")):
        df = (spark.read.option("header", True).csv(os.path.join(ORIGEM, arquivo))
              .withColumn("_ingestao", f.lit(HOJE)))
        _grava(df, raiz, nome)


def silver(spark, raiz):
    """Limpa e tipa: uma versao atual por cliente, e os pedidos que fecharam."""
    br_cli = spark.read.parquet(caminho(raiz, "bronze_clientes"))
    ordem = Window.partitionBy("cliente_id").orderBy(f.col("data_cadastro").desc())
    silver_clientes = (br_cli
        .withColumn("cliente_id", f.col("cliente_id").cast(IntegerType()))
        .withColumn("data_cadastro", f.to_date("data_cadastro"))
        .withColumn("email", f.when((f.col("email").isNull()) | (f.col("email") == ""), f.lit("desconhecido"))
                    .otherwise(f.col("email")))
        .withColumn("_rn", f.row_number().over(ordem))
        .filter(f.col("_rn") == 1)
        .drop("_rn", "_ingestao")
        .select("cliente_id", "nome", "cidade", "uf", "email", "cpf", "segmento", "data_cadastro"))
    _grava(silver_clientes, raiz, "silver_clientes")

    br_ped = spark.read.parquet(caminho(raiz, "bronze_pedidos"))
    silver_pedidos = (br_ped
        .withColumn("pedido_id", f.col("pedido_id").cast(IntegerType()))
        .withColumn("cliente_id", f.col("cliente_id").cast(IntegerType()))
        .withColumn("data_pedido", f.to_date("data_pedido"))
        .filter(f.col("status") != "rascunho")
        .select("pedido_id", "cliente_id", "data_pedido", "status", "canal"))
    _grava(silver_pedidos, raiz, "silver_pedidos")

    br_it = spark.read.parquet(caminho(raiz, "bronze_itens"))
    validos = silver_pedidos.select("pedido_id")
    silver_itens = (br_it
        .withColumn("pedido_id", f.col("pedido_id").cast(IntegerType()))
        .withColumn("quantidade", f.col("quantidade").cast(IntegerType()))
        .withColumn("preco_unitario", f.col("preco_unitario").cast("double"))
        .join(validos, "pedido_id", "inner")
        .withColumn("valor", f.round(f.col("quantidade") * f.col("preco_unitario"), 2))
        .select("pedido_id", "produto", "categoria", "quantidade", "preco_unitario", "valor"))
    _grava(silver_itens, raiz, "silver_itens")


# ---------------------------------------------------------------- etapa 2
def gold_vendas_categoria(spark, raiz):
    """Faturamento e itens por categoria, so dos pedidos concluidos."""
    pedidos = spark.read.parquet(caminho(raiz, "silver_pedidos")).filter(f.col("status") == "concluido")
    itens = spark.read.parquet(caminho(raiz, "silver_itens"))
    gold = (itens.join(pedidos.select("pedido_id"), "pedido_id", "inner")
            .groupBy("categoria")
            .agg(f.count(f.lit(1)).alias("qtd_itens"),
                 f.round(f.sum("valor"), 2).alias("faturamento"))
            .orderBy("categoria"))
    _grava(gold, raiz, "gold_vendas_categoria")


# ---------------------------------------------------------------- etapa 3
def gold_base_cliente(spark, raiz):
    """Uma linha por cliente que ja fechou pedido: a base para analise."""
    pedidos = spark.read.parquet(caminho(raiz, "silver_pedidos")).filter(f.col("status") == "concluido")
    itens = spark.read.parquet(caminho(raiz, "silver_itens"))
    clientes = spark.read.parquet(caminho(raiz, "silver_clientes"))

    valor_pedido = (itens.join(pedidos.select("pedido_id", "cliente_id", "data_pedido"), "pedido_id", "inner")
                    .groupBy("pedido_id", "cliente_id", "data_pedido")
                    .agg(f.round(f.sum("valor"), 2).alias("valor_pedido"))
                    .cache())
    por_cliente = (valor_pedido.groupBy("cliente_id")
        .agg(f.count(f.lit(1)).alias("qtd_pedidos"),
             f.round(f.sum("valor_pedido"), 2).alias("total_gasto"),
             f.round(f.avg("valor_pedido"), 2).alias("ticket_medio"),
             f.min("data_pedido").alias("primeiro_pedido"),
             f.max("data_pedido").alias("ultimo_pedido")))
    base = (por_cliente.join(clientes, "cliente_id", "inner")
        .withColumn("recencia_dias", f.datediff(f.lit(HOJE).cast("date"), f.col("ultimo_pedido")))
        .select("cliente_id", "nome", "cpf", "email", "uf", "segmento",
                "qtd_pedidos", "total_gasto", "ticket_medio", "primeiro_pedido", "recencia_dias")
        .orderBy("cliente_id"))
    _grava(base, raiz, "gold_base_cliente")
    valor_pedido.unpersist()


# ---------------------------------------------------------------- etapa 4
def qualidade_lote(spark, raiz):
    """Aplica as regras de qualidade ao lote do dia: aprova o bom, barra o ruim."""
    clientes = spark.read.parquet(caminho(raiz, "silver_clientes")).select("cliente_id").distinct()
    ids = [r.cliente_id for r in clientes.collect()]
    lote = (spark.read.option("header", True).csv(os.path.join(LOTE, "pedidos_novos.csv"))
            .withColumn("pedido_id", f.col("pedido_id").cast(IntegerType()))
            .withColumn("cliente_id", f.col("cliente_id").cast(IntegerType()))
            .withColumn("valor", f.col("valor").cast("double"))
            .withColumn("data_valida", f.try_to_date("data_pedido")))
    motivo = (f.when(~f.col("cliente_id").isin(ids), f.lit("cliente inexistente"))
              .when(f.col("valor").isNull() | (f.col("valor") <= 0), f.lit("valor nao positivo"))
              .when(f.col("valor") >= 1000000, f.lit("valor absurdo (outlier)"))
              .when(f.col("status").isNull() | ~f.col("status").isin(STATUS_VALIDOS), f.lit("status fora do dominio"))
              .when(f.col("canal").isNull() | ~f.col("canal").isin(CANAIS_VALIDOS), f.lit("canal fora do dominio"))
              .when(f.col("data_valida").isNull() | (f.col("data_valida") < f.lit("2026-01-01").cast("date")),
                    f.lit("data invalida"))
              .otherwise(f.lit(None)))
    marcado = lote.withColumn("motivo", motivo)
    aprovado = marcado.filter(f.col("motivo").isNull()).drop("motivo", "data_valida")
    reprovado = marcado.filter(f.col("motivo").isNotNull()).select("pedido_id", "cliente_id", "motivo")
    _grava(aprovado, raiz, "gold_lote_aprovado")
    _grava(reprovado, raiz, "gold_lote_reprovado")


# ---------------------------------------------------------------- etapa 5
def dicionario_ia(spark, raiz):
    """A IA descreve e classifica cada coluna da base (saida gravada, deterministica)."""
    with open(os.path.join(RAIZ, "gabarito", "ia_respostas.json"), encoding="utf-8") as fh:
        ia = json.load(fh)
    base = spark.read.parquet(caminho(raiz, "gold_base_cliente"))
    cat = _cat(raiz)
    dic = {"tabela": "gold_base_cliente", "gerado_por": "ia", "colunas": {}}
    for col, tipo in base.dtypes:
        r = ia["colunas"][col]
        dic["colunas"][col] = {"tipo": tipo, "descricao": r["descricao"], "classificacao": r["classificacao"]}
    os.makedirs(cat, exist_ok=True)
    with open(os.path.join(cat, "dicionario.json"), "w", encoding="utf-8") as fh:
        json.dump(dic, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


# ---------------------------------------------------------------- etapa 6
CORRECOES = {"cpf": "sensivel", "email": "sensivel"}      # o que a IA errou


def revisao_humana(spark, raiz):
    """A pessoa corrige o que a IA classificou errado, e o registro diz por quem."""
    cat = _cat(raiz)
    caminho_dic = os.path.join(cat, "dicionario.json")
    with open(caminho_dic, encoding="utf-8") as fh:
        dic = json.load(fh)
    revisao = []
    for col, para in CORRECOES.items():
        de = dic["colunas"][col]["classificacao"]
        dic["colunas"][col]["classificacao"] = para
        revisao.append({"coluna": col, "de": de, "para": para,
                        "revisado_por": "equipe de dados", "data": HOJE})
    dic["revisado"] = True
    with open(caminho_dic, "w", encoding="utf-8") as fh:
        json.dump(dic, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    with open(os.path.join(cat, "revisao.json"), "w", encoding="utf-8") as fh:
        json.dump({"revisoes": revisao}, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


ETAPAS = {
    1: [bronze, silver],
    2: [gold_vendas_categoria],
    3: [gold_base_cliente],
    4: [qualidade_lote],
    5: [dicionario_ia],
    6: [revisao_humana],
}


def construir_etapa(spark, raiz, n):
    for fn in ETAPAS[n]:
        fn(spark, raiz)


def construir_ate(spark, raiz, n):
    for etapa in range(1, n + 1):
        construir_etapa(spark, raiz, etapa)
