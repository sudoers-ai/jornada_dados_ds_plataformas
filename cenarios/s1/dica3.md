**Dica 3: como decidir.** Dado pessoal vazado não tem volta: a tolerância é zero.
Com 40% de erro nas colunas "público", **não** dá para publicar a classificação da IA
sem revisão. Preencha `PUBLICAR_DIRETO = "nao"`, `MARCADAS_PUBLICO = 5`,
`TAXA_ERRO = 0.4` e `CORRIGIR = {"cpf": "sensivel", "email": "sensivel"}`. A revisão
humana (etapa 6) é obrigatória antes de liberar.
