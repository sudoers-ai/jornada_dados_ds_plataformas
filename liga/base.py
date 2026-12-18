# -*- coding: utf-8 -*-
"""
Base da disciplina: onde ficam os dados, as cores do terminal e a sessao Spark.

O "lago" (lakehouse) do aluno fica em dados/lakehouse/: uma pasta Parquet por
tabela. A conferencia constroi a referencia num lago a parte (dados/lakehouse_ref/)
e compara. Os dois saem dos MESMOS arquivos de origem, com semente fixa, entao a
conferencia por numeros exatos vale em qualquer maquina.
"""
import os

V, A, R, C, N, F = "\033[92m", "\033[93m", "\033[91m", "\033[90m", "\033[1m", "\033[0m"

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGEM = os.path.join(RAIZ, "dados", "origem")
LOTE = os.path.join(RAIZ, "dados", "lote")
LAGO = os.path.join(RAIZ, "dados", "lakehouse")          # as tabelas do aluno
LAGO_REF = os.path.join(RAIZ, "dados", "lakehouse_ref")  # a referencia da conferencia
CATALOGO = os.path.join(RAIZ, "catalogo")                # o dicionario e a revisao
CATALOGO_REF = os.path.join(RAIZ, "dados", "catalogo_ref")
QUALIDADE = os.path.join(RAIZ, "qualidade")

_SPARK = None


def spark():
    """Uma sessao Spark local, enxuta (cabe numa maquina de 8 GB)."""
    global _SPARK
    if _SPARK is None:
        from pyspark.sql import SparkSession
        _SPARK = (SparkSession.builder
                  .appName("liga_plataformas")
                  .master("local[1]")
                  .config("spark.driver.memory", "1g")
                  .config("spark.driver.host", "127.0.0.1")
                  .config("spark.sql.shuffle.partitions", "4")
                  .config("spark.sql.session.timeZone", "America/Sao_Paulo")
                  .config("spark.ui.enabled", "false")
                  .getOrCreate())
        _SPARK.sparkContext.setLogLevel("ERROR")
    return _SPARK


def caminho(raiz, tabela):
    return os.path.join(raiz, tabela)


def tem(tabela, raiz=LAGO):
    """A tabela foi escrita no lago?"""
    p = caminho(raiz, tabela)
    return os.path.isdir(p) and any(n.endswith(".parquet") for n in os.listdir(p))


def ler(tabela, raiz=LAGO):
    """Le uma tabela do lago como DataFrame Spark."""
    return spark().read.parquet(caminho(raiz, tabela))


def gravar(df, tabela, raiz=LAGO):
    """Grava uma tabela no lago (sobrescreve)."""
    df.write.mode("overwrite").parquet(caminho(raiz, tabela))


def contar(tabela, raiz=LAGO):
    return ler(tabela, raiz).count() if tem(tabela, raiz) else None
