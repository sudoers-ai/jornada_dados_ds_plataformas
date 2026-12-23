# 2️⃣ O primeiro job em Spark

> ⬅️ Anterior: [1. etapa](../01_as_camadas/README.md) · [README principal](../../README.md) · Etapa 2 de 6

| | |
|---|---|
| **Notebook** | `notebooks/02_primeiro_job_spark.ipynb` |
| **Você constrói** | `gold_vendas_categoria` |
| **A prova** | `make conferir e=2` |

## 🎯 Por que esta etapa existe

Agora a primeira transformação de verdade: o **faturamento por categoria**, só dos pedidos concluídos. Você faz de dois jeitos — pela **API de DataFrame** e por **Spark SQL** — e prova que dão o mesmo resultado. É o coração do Spark: você descreve a transformação, e a avaliação preguiçosa (*lazy*) decide como executar; a forma de escrever não muda a resposta.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Como Spark Processa Dados  Particionamento é Essencial!](https://www.youtube.com/shorts/0MiaV2wY-gg) — corte rápido
- [Aula 05 - Ingestão Processamento](https://www.youtube.com/watch?v=Zf_tqpZoC0w)
- [Aula 04 -  SQL](https://www.youtube.com/watch?v=zKQw_96fhd8)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra **`02_primeiro_job_spark.ipynb`** no JupyterLab (http://localhost:9388), na pasta `notebooks`.
2. Rode as células em ordem (`Shift + Enter`), **lendo o texto entre elas** — é ali que está a aula.
3. A célula de **construir** salva as tabelas no seu lago (`dados/lakehouse/`). A última célula roda a conferência.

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

A conferência compara a sua tabela com uma **referência** construída a partir dos mesmos arquivos de origem: a contagem exata e o conteúdo, linha a linha. Como os dados têm semente fixa, a referência é a mesma em qualquer máquina.

## 🧪 Experimente errar (recomendado)

Tire o filtro `status == "concluido"` da célula 2.1 e rode: o faturamento sobe (passa a contar cancelados), e a conferência aponta que o conteúdo não bate.

Desfaça (`Ctrl + Z` na célula), rode de novo e confira até voltar o ✅. A conferência não mexe no seu trabalho: pode repetir à vontade.

## ✍️ Sua vez

Na célula 2.2, antes de rodar, **anote qual categoria você acha que fatura mais**. Depois confira na saída. (Dica: olhe o preço médio de cada categoria.)

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `... linhas, esperado ...` | Erro de contagem: reveja os filtros e as junções |
| `a chave ... se repete` | Uma junção multiplicou linhas; agregue antes de juntar |
| Quero refazer do zero | `make refazer e=2` apaga as tabelas desta etapa |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Rodei o notebook inteiro, sem erro
* [ ] `make conferir e=2` termina com **✅ Etapa 2 conferida**
* [ ] Respondi a **Sua vez**


---

# ➡️ Continue em [trilha/03_preparar_em_escala/README.md](../03_preparar_em_escala/README.md)
