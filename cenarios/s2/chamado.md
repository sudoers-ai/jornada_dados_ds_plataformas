# Até que valor um pedido é de verdade?

**De:** Diego, da Engenharia de Dados

> A regra de qualidade barra pedido com "valor absurdo" acima de R$ 1.000.000. Só que
> ela barrou um contrato de atacado **legítimo** de R$ 1,5 milhão, e ao mesmo tempo
> passaram uns valores com zeros a mais (erro de digitação). Qual limite eu uso para
> barrar o erro sem barrar o cliente de verdade?

**Está resolvido quando:** o `chamados/s2.py` escolhe um limite que barra todos os erros e nenhum pedido legítimo, e mostra as contas.

## Como resolver

1. Abra `chamados/valores_s2.csv`: os valores dos pedidos. Ordene e veja onde está o salto.
2. No `chamados/s2.py`, preencha `LIMITE` (a partir de qual valor um pedido é tratado como erro), `BARRADOS` (quantos o seu limite barra) e `BONS_BARRADOS` (quantos pedidos legítimos o seu limite barra — tem que ser 0).
3. Confira: `make conferir c=s2`

Subir demais deixa passar erro; descer demais barra cliente de verdade.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA) — corte rápido
<!-- videos:fim -->
