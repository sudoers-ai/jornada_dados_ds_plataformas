**Dica 3: como resolver.** Inflaram os clientes que têm pedido com mais de um item:
`INFLADOS = [1, 3]`. O total certo some cada pedido uma vez: `TOTAL_CORRETO = {1: 300.0,
2: 50.0, 3: 450.0}`. A `CAUSA`: a junção com os itens repetiu o valor do pedido (uma vez
por item). Se precisar dos itens, agregue o valor por pedido antes de juntar.
