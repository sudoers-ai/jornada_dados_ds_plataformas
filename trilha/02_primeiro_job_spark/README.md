# 2️⃣ O primeiro job em Spark

> ⬅️ Anterior: [1. etapa](../01_as_camadas/README.md) · [README principal](../../README.md) · Etapa 2 de 6

| | |
|---|---|
| **Notebook** | `notebooks/02_primeiro_job_spark.ipynb` |
| **Você constrói** | `gold_vendas_categoria` |
| **A prova** | `make conferir e=2` |

## 🎯 Por que esta etapa existe

Agora a primeira transformação de verdade: o **faturamento por categoria**, só dos pedidos concluídos. A aula mostra, num exemplo, que a **API de DataFrame** e o **Spark SQL** dão o mesmo resultado; o faturamento por categoria é você quem monta, do jeito que preferir. É o coração do Spark: você descreve a transformação, e a avaliação preguiçosa (*lazy*) decide como executar; a forma de escrever não muda a resposta.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Como Spark Processa Dados  Particionamento é Essencial!](https://www.youtube.com/shorts/0MiaV2wY-gg) — corte rápido
- [Aula 05 - Ingestão Processamento](https://www.youtube.com/watch?v=Zf_tqpZoC0w)
- [Aula 04 -  SQL](https://www.youtube.com/watch?v=zKQw_96fhd8)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra **`02_primeiro_job_spark.ipynb`** no JupyterLab (http://localhost:9388), na pasta `notebooks`.
2. Rode as células em ordem (`Shift + Enter`), **lendo o texto entre elas** — é ali que está a aula.
3. Preencha a célula **✋ Sua vez**. A célula seguinte grava o resultado no seu lago e a última roda a conferência.

## ✅ A prova

No notebook, a última célula chama `conferir(2)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=2
```

```text
Conferindo a etapa 2 - O primeiro job em Spark

  ✅ gold_vendas_categoria: 12 linhas, conteudo igual a referencia

✅ Etapa 2 conferida.
```

A conferência compara a sua tabela com a **referência** da etapa: a contagem exata e o conteúdo, linha a linha. Como os dados têm semente fixa, a referência é a mesma em qualquer máquina.

## 🧪 Experimente errar (recomendado)

Na sua célula, tire o filtro `status == "concluido"` e rode: o faturamento sobe (passa a contar cancelados), e a conferência aponta que o conteúdo não bate.

Desfaça (`Ctrl + Z` na célula), rode de novo e confira até voltar o ✅. A conferência não mexe no seu trabalho: pode repetir à vontade.

## ✍️ Sua vez

Depois do exemplo por canal, monte o `gold`: o faturamento e a quantidade de itens **por categoria**, só dos pedidos concluídos. São cerca de 10 minutos.

Para pensar: antes de rodar, **anote qual categoria você acha que fatura mais**. Depois confira na saída.

O notebook roda inteiro mesmo sem a célula **✋ Sua vez**, mas a etapa só passa com ela preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `... linhas, esperado ...` | Erro de contagem: reveja os filtros e as junções |
| `a chave ... se repete` | Uma junção multiplicou linhas; agregue antes de juntar |
| `ainda nao existe` | A célula «Sua vez» ficou em branco: preencha e rode o notebook até o fim |
| Quero refazer do zero | `make refazer e=2` apaga as tabelas desta etapa |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Rodei o notebook inteiro, sem erro
* [ ] `make conferir e=2` termina com **✅ Etapa 2 conferida**
* [ ] Preenchi a célula **Sua vez**


---

# ➡️ Continue em [trilha/03_preparar_em_escala/README.md](../03_preparar_em_escala/README.md)
