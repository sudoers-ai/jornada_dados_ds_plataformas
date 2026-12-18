# Esta lista pode ir para o parceiro?

**De:** Renata, de Parcerias

> Fechamos uma ação com um parceiro **externo** e vou mandar uma lista de clientes da
> base `gold_base_cliente` para ele. Quais colunas eu posso incluir sem vazar nada? Não
> quero mandar dado pessoal por engano.

**Está resolvido quando:** o `chamados/j2.py` lista, em `PODEM_SAIR`, exatamente as colunas de classificação **publico** — e nenhuma coluna sensível.

## Como resolver

1. Abra o `chamados/j2.py` e veja a lista de colunas da base com a classificação de cada uma.
2. Preencha `PODEM_SAIR` só com as colunas que podem sair para fora.
3. Confira: `make conferir c=j2`

Lembre-se do que você revisou na etapa 6: CPF e e-mail são **sensíveis**.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Um pouco de governança](https://medium.com/@aquino.vale/um-pouco-de-governan%C3%A7a-dcceb5b874f2) — artigo
<!-- videos:fim -->
