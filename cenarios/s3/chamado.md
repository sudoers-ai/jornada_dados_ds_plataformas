# Guardar a base pronta ou calcular a cada consulta?

**De:** Lia, da Ciência de Dados

> Toda consulta à `gold_base_cliente` está recalculando a base inteira a partir da
> silver, e são muitas consultas por dia. Vale a pena **guardar a base pronta**
> (materializar) e dar um refresh por dia, ou é melhor calcular na hora? Me ajuda a
> decidir com conta, não no achismo.

**Está resolvido quando:** o `chamados/s3.py` traz o custo diário das duas opções e decide qual sai mais barato.

## Como resolver

1. Abra `chamados/custos_s3.csv`: as consultas por dia e o custo de calcular, de ler a tabela pronta e de dar um refresh.
2. No `chamados/s3.py`, preencha `CUSTO_CALCULAR_NA_HORA`, `CUSTO_MATERIALIZAR` (os dois em segundos por dia) e `DECISAO` ("materializar" ou "na_hora").
3. Confira: `make conferir c=s3`

Pense no custo de um dia inteiro, somando todas as consultas.
