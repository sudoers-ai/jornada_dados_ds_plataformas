**Dica 2: o que é.** Pegue as linhas repetidas (mesmo `cliente_id`) e compare
coluna a coluna: `qtd_pedidos` e `total_gasto` são **iguais** nas duas, mas `uf` e
`data_cadastro` **mudam**. Ou seja, a parte que vem dos pedidos está certa — o que
está em dobro é o **cadastro do cliente** (o mesmo cliente se recadastrou).
