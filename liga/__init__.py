# -*- coding: utf-8 -*-
"""
Ferramentas da disciplina de Plataformas de Dados. Nos notebooks:

    from liga import spark, ler, gravar, conferir, progresso

    spark()                -> a sessao Spark da disciplina
    ler("silver_pedidos")  -> um DataFrame Spark com a sua tabela
    gravar(df, "silver_x") -> grava a tabela no lago (dados/lakehouse/)
    conferir(3)            -> compara a etapa 3 com a referencia
    progresso()            -> o seu placar na trilha
"""
from liga.base import spark, ler, gravar, tem, contar   # noqa: F401
from liga.conferir import conferir                       # noqa: F401
from liga.progresso import progresso                      # noqa: F401
