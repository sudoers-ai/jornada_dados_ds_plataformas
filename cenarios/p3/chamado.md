# O dicionário não bate com a base

**De:** Marina, do Marketing

> Fui usar o dicionário de dados da `gold_base_cliente` e ele não bate com a tabela:
> tem uma coluna na base que **não está descrita** em lugar nenhum, e o dicionário
> descreve uma coluna que **não existe mais** na base. Quais são? Assim eu não confio
> no dicionário.

**Está resolvido quando:** o `chamados/p3.py` lista a coluna da base sem descrição e a coluna do dicionário que não existe mais.

## Como resolver

1. Abra `chamados/colunas_base_p3.txt` (as colunas que a base tem hoje) e `chamados/dicionario_p3.json` (o que o dicionário descreve).
2. No `chamados/p3.py`, preencha `SEM_DESCRICAO` (coluna na base e fora do dicionário) e `SOBRANDO` (coluna no dicionário e fora da base).
3. Confira: `make conferir c=p3`

Compare as duas listas de colunas, nos dois sentidos.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Contrato de Dados  Evite Problemas e Colabore Melhor](https://www.youtube.com/shorts/34VocKcma38) — corte rápido
- [Um pouco de governança](https://medium.com/@aquino.vale/um-pouco-de-governan%C3%A7a-dcceb5b874f2) — artigo
<!-- videos:fim -->
