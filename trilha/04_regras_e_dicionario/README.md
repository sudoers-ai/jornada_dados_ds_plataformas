# 4️⃣ Regras e dicionário

> ⬅️ Anterior: [3. etapa](../03_preparar_em_escala/README.md) · [README principal](../../README.md) · Etapa 4 de 6

| | |
|---|---|
| **Notebook** | `notebooks/04_regras_e_dicionario.ipynb` |
| **Você constrói** | `gold_lote_aprovado e gold_lote_reprovado` |
| **A prova** | `make conferir e=4` |

## 🎯 Por que esta etapa existe

Chegou o lote do dia: 200 pedidos bons e **12 com defeito plantado**. As **regras de qualidade** barram o que está errado antes de entrar na plataforma — cliente inexistente, valor não positivo, status ou canal fora do domínio, data inválida, valor absurdo. Cada defeito é barrado com um **motivo**, que vira metadado da carga.

> 💡 No Spark 4 (modo ANSI), converter uma data inválida com `to_date` daria **erro** e derrubaria o job. A trilha usa `try_to_date`, que devolve **nulo** em vez de quebrar — e a regra barra o nulo como «data invalida». É o padrão para validar dado sujo em ANSI: converter com tolerância, depois barrar pelo resultado.

<!-- videos:inicio -->
## 🎬 Vídeos e artigos desta etapa

- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA) — corte rápido
- [Aula 01 - Qualidade em Dados](https://www.youtube.com/watch?v=FdxxQfWHMeQ)
- [Aula 02 - Governança de Dados](https://www.youtube.com/watch?v=SaSXiymcBUE)
- [Um pouco de governança](https://medium.com/@aquino.vale/um-pouco-de-governan%C3%A7a-dcceb5b874f2) — artigo
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra **`04_regras_e_dicionario.ipynb`** no JupyterLab (http://localhost:9388), na pasta `notebooks`.
2. Rode as células em ordem (`Shift + Enter`), **lendo o texto entre elas** — é ali que está a aula.
3. Preencha a célula **✋ Sua vez**. A célula seguinte grava o resultado no seu lago e a última roda a conferência.

## ✅ A prova

No notebook, a última célula chama `conferir(4)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=4
```

```text
Conferindo a etapa 4 - Regras e dicionário

  ✅ gold_lote_aprovado: 200 linhas, conteudo igual a referencia
  ✅ gold_lote_reprovado: 12 linhas, conteudo igual a referencia

✅ Etapa 4 conferida.
```

A conferência compara a sua tabela com a **referência** da etapa: a contagem exata e o conteúdo, linha a linha. Como os dados têm semente fixa, a referência é a mesma em qualquer máquina.

## 🧪 Experimente errar (recomendado)

Na sua célula, tire a regra do valor não positivo e rode: dois pedidos ruins passam, o `gold_lote_aprovado` vai a 202 e a conferência aponta a diferença.

Desfaça (`Ctrl + Z` na célula), rode de novo e confira até voltar o ✅. A conferência não mexe no seu trabalho: pode repetir à vontade.

## ✍️ Sua vez

Na seção **✋ Sua vez**, escreva a coluna `motivo`: as regras de qualidade, na tabela do notebook, que separam o pedido bom do defeituoso. São cerca de 15 minutos.

Para pensar: olhe a célula 4.1 e **liste, no papel, os 12 defeitos** antes de rodar. Depois compare com a coluna `motivo` do `gold_lote_reprovado`.

O notebook roda inteiro mesmo sem a célula **✋ Sua vez**, mas a etapa só passa com ela preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `... linhas, esperado ...` | Erro de contagem: reveja os filtros e as junções |
| `a chave ... se repete` | Uma junção multiplicou linhas; agregue antes de juntar |
| `ainda nao existe` | A célula «Sua vez» ficou em branco: preencha e rode o notebook até o fim |
| Quero refazer do zero | `make refazer e=4` apaga as tabelas desta etapa |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=4` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Rodei o notebook inteiro, sem erro
* [ ] `make conferir e=4` termina com **✅ Etapa 4 conferida**
* [ ] Preenchi a célula **Sua vez**


---

# ➡️ Continue em [trilha/05_ia_descreve_classifica/README.md](../05_ia_descreve_classifica/README.md)
