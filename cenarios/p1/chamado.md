# A base tem cliente em dobro

**De:** Lia, da Ciência de Dados

> Fui contar os clientes da `gold_base_cliente` para a análise e o número veio maior
> do que eu esperava: alguns clientes aparecem em **mais de uma linha**. A base
> devia ter uma linha por cliente. De onde vem essa duplicata? E quantas linhas
> sobram?

**Está resolvido quando:** o `chamados/p1.py` aponta os clientes em dobro, diz de onde vem a duplicata e quantas linhas sobram.

## Como resolver

1. Abra a amostra em `chamados/base_p1.csv`: é um pedaço da base, com a data de cadastro.
2. No `chamados/p1.py`, preencha `DUPLICADOS` (os cliente_id repetidos), `ONDE` (de qual tabela nasce a duplicata) e `LINHAS_A_MAIS` (quantas linhas há além de uma por cliente).
3. Confira: `make conferir c=p1`

Compare as linhas repetidas: o que muda entre elas, e o que fica igual.
