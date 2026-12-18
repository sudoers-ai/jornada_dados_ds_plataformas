# A IA marcou um dado sensível como público

**De:** Rafael, do Jurídico

> A IA classificou as colunas da `gold_base_cliente` e quer publicar isso como está.
> Reparei que ela marcou o **CPF** e o **e-mail** como **público**. Isso não pode ir
> para fora. Antes de eu liberar: podemos publicar a classificação da IA direto, ou
> precisa de revisão? E qual é o tamanho desse erro?

**Está resolvido quando:** o `chamados/s1.py` corrige o que a IA errou, mostra o tamanho do erro com número e decide se a classificação da IA pode ir ao ar sem revisão.

## Como resolver

1. Abra `chamados/ia_s1.json`: é a classificação que a IA deu para cada coluna.
2. No `chamados/s1.py`, preencha `CORRIGIR` (as colunas que a IA errou, com a classe certa), `MARCADAS_PUBLICO` (quantas a IA marcou como público), `TAXA_ERRO` (fração dessas que eram sensíveis) e `PUBLICAR_DIRETO` ("sim" ou "não").
3. Confira: `make conferir c=s1`

Lembre do j2: CPF e e-mail são dados pessoais (sensíveis).

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Um pouco de governança](https://medium.com/@aquino.vale/um-pouco-de-governan%C3%A7a-dcceb5b874f2) — artigo
<!-- videos:fim -->
