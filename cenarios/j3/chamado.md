# Um defeito passou pela validação

**De:** Diego, da Engenharia de Dados

> Entrou no lote de ontem um pedido com **valor negativo**, e a nossa validação deixou
> passar. A função que decide se um pedido entra está em `chamados/j3.py`. Deve estar
> faltando uma regra. Conserta aí, mas sem recusar os pedidos bons.

**Está resolvido quando:** nenhum pedido com valor menor ou igual a zero é aprovado, e os pedidos bons continuam passando (8 aprovados, 4 barrados).

## Como resolver

1. Rode e veja o lote: o `make cenario` deixou `chamados/lote_j3.csv`.
2. Corrija a função `valido` em `chamados/j3.py` (falta uma regra).
3. Confira: `make conferir c=j3`

Não mexa no lote: ele chega assim, e é a validação que precisa pegar o defeito.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA) — corte rápido
<!-- videos:fim -->
