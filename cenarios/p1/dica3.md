**Dica 3: como resolver.** A duplicata nasce na tabela de **clientes**: ela ficou
com mais de uma linha por cliente, e o join com os pedidos repetiu tudo. Preencha
`ONDE = "clientes"`, `DUPLICADOS = [101, 104]` e `LINHAS_A_MAIS = 2`. A correção (na
etapa 3) é manter só o cadastro mais recente de cada cliente, com uma janela
`row_number()` por `data_cadastro`.
