# 3️⃣ Preparar em escala

> ⬅️ Anterior: [2. etapa](../02_primeiro_job_spark/README.md) · [README principal](../../README.md) · Etapa 3 de 6

| | |
|---|---|
| **Notebook** | `notebooks/03_preparar_em_escala.ipynb` |
| **Você constrói** | `gold_base_cliente` |
| **A prova** | `make conferir e=3` |

## 🎯 Por que esta etapa existe

A **base de análise** junta pedidos, itens e clientes numa tabela com **uma linha por cliente**: quantos pedidos fez, quanto gastou, o ticket médio e há quantos dias comprou pela última vez (a *recência*, em relação a 2026-09-01). Três técnicas aparecem: **junção**, **agregação** e **cache** — guardar na memória o resultado que vai ser reaproveitado, para o Spark não recalcular.

O erro clássico é **juntar antes de agregar** e multiplicar linhas. Some o valor de cada pedido primeiro; só depois agregue por cliente.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [ETL ou ELT? A escolha certa faz diferença!](https://www.youtube.com/shorts/mx1U1QcI9pk) — corte rápido
- [Curso Montando Data Lake para Engenheiro de Dados (Big Data) - Aula 01](https://www.youtube.com/watch?v=UhSOvKt2BrA)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra **`03_preparar_em_escala.ipynb`** no JupyterLab (http://localhost:9388), na pasta `notebooks`.
2. Rode as células em ordem (`Shift + Enter`), **lendo o texto entre elas** — é ali que está a aula.
3. Preencha a célula **✋ Sua vez**. A célula seguinte grava o resultado no seu lago e a última roda a conferência.

## ✅ A prova

No notebook, a última célula chama `conferir(3)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=3
```

```text
Conferindo a etapa 3 - Preparar em escala

  ✅ gold_base_cliente: 495 linhas, conteudo igual a referencia

✅ Etapa 3 conferida.
```

A conferência compara a sua tabela com a **referência** da etapa: a contagem exata e o conteúdo, linha a linha. Como os dados têm semente fixa, a referência é a mesma em qualquer máquina.

## 🧪 Experimente errar (recomendado)

Na sua célula, junte a base de clientes com o `valor_pedido` sem agrupar por cliente e veja o grão quebrar: a conferência avisa que a chave `cliente_id` se repete.

Desfaça (`Ctrl + Z` na célula), rode de novo e confira até voltar o ✅. A conferência não mexe no seu trabalho: pode repetir à vontade.

## ✍️ Sua vez

Na seção **✋ Sua vez**, monte o DataFrame `base`: uma linha por cliente, com a quantidade de pedidos, o total gasto, o ticket médio, o primeiro pedido e a recência. São cerca de 15 minutos.

Para pensar: a base tem menos linhas do que a Liga tem de clientes. **Por que alguns ficaram de fora?**

O notebook roda inteiro mesmo sem a célula **✋ Sua vez**, mas a etapa só passa com ela preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `... linhas, esperado ...` | Erro de contagem: reveja os filtros e as junções |
| `a chave ... se repete` | Uma junção multiplicou linhas; agregue antes de juntar |
| `ainda nao existe` | A célula «Sua vez» ficou em branco: preencha e rode o notebook até o fim |
| Quero refazer do zero | `make refazer e=3` apaga as tabelas desta etapa |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=3` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Rodei o notebook inteiro, sem erro
* [ ] `make conferir e=3` termina com **✅ Etapa 3 conferida**
* [ ] Preenchi a célula **Sua vez**


---

# ➡️ Continue em [trilha/04_regras_e_dicionario/README.md](../04_regras_e_dicionario/README.md)
