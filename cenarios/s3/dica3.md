**Dica 3: como decidir.** `170` é muito menor que `3600`: **materialize** a base
(a camada gold pronta para consumo). Preencha `CUSTO_CALCULAR_NA_HORA = 3600`,
`CUSTO_MATERIALIZAR = 170` e `DECISAO = "materializar"`. O trade-off: a base fica
"velha" até o próximo refresh; como ela muda uma vez por dia, isso é aceitável.
