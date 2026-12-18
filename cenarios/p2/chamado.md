# O total gasto não bate com os pedidos

**De:** Renata, de Parcerias

> Pedi para alguém calcular o total gasto por cliente e o número veio **alto demais**:
> um cliente que fez dois pedidos de R$ 100 e R$ 200 apareceu com R$ 400. A conta
> juntou os pedidos com a tabela de itens e somou o valor do pedido. O que aconteceu,
> e qual é o total certo de cada cliente?

**Está resolvido quando:** o `chamados/p2.py` aponta os clientes com o total inflado, diz a causa e traz o total correto de cada cliente.

## Como resolver

1. Abra `chamados/pedidos_p2.csv` (um valor por pedido) e `chamados/itens_p2.csv` (os itens de cada pedido).
2. No `chamados/p2.py`, preencha `INFLADOS` (os cliente_id com total maior que o verdadeiro), `TOTAL_CORRETO` (o total certo por cliente) e `CAUSA` (por que inflou).
3. Confira: `make conferir c=p2`

Repare quantos itens cada pedido tem antes de somar.
