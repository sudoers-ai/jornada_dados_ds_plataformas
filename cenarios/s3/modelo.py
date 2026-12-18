# -*- coding: utf-8 -*-
# Chamado s3 — decidir entre materializar a gold_base_cliente (um refresh por dia,
# leituras baratas) ou calcular do zero a cada consulta. Traga a conta de um dia.
#
# Os números estão em chamados/custos_s3.csv. Confira:  make conferir c=s3

# Custo de um dia calculando a base a cada consulta (segundos):
CUSTO_CALCULAR_NA_HORA = 0

# Custo de um dia materializando (um refresh + as leituras baratas), em segundos:
CUSTO_MATERIALIZAR = 0

# Qual sai mais barato? "materializar" ou "na_hora"
DECISAO = "(preencher)"
