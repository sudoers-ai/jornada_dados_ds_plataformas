# 📖 Glossário

> ⬅️ [README principal](../README.md)

| Termo | O que é |
|---|---|
| **Data lake** | um repositório de arquivos (CSV, JSON, Parquet) em qualquer formato, barato e flexível |
| **Data warehouse (DW)** | um banco com tabelas modeladas para análise, mais rígido e mais rápido para consulta |
| **Lakehouse** | o meio-termo: arquivos no lake com tabela, tipo e qualidade de um DW |
| **Camadas (medalhão)** | bronze (cru), silver (limpo e tipado), gold (pronto para análise) |
| **Parquet** | formato de arquivo colunar, comprimido, padrão em plataformas de dados |
| **Apache Spark** | motor que processa dados em paralelo; aqui, em modo local, dentro do container |
| **DataFrame** | uma tabela em memória distribuída no Spark, com colunas e tipos |
| **Transformação x ação** | transformação (`filter`, `groupBy`) só descreve; a ação (`count`, `show`) executa |
| **Avaliação preguiçosa (lazy)** | o Spark só calcula quando uma ação pede o resultado |
| **Spark SQL** | escrever a mesma transformação em SQL, sobre os DataFrames |
| **Junção (join)** | combinar duas tabelas por uma chave |
| **Função de janela** | um cálculo sobre um grupo de linhas relacionadas (ranking, média móvel) |
| **Cache** | guardar na memória um resultado reaproveitado, para o Spark não recalcular |
| **Grão** | o que uma linha representa (um cliente? um pedido? um item?) |
| **Metadado** | dado sobre o dado: o tipo, a descrição e a classificação de cada coluna |
| **Dicionário de dados** | a tabela de metadados: o que cada coluna significa |
| **Classificação (público/interno/sensível)** | o quanto um dado pode circular; sensível = dado pessoal |
| **Regra de qualidade** | uma checagem que barra dado inválido antes de ele entrar na plataforma |
