# 5️⃣ A IA descreve e classifica

> ⬅️ Anterior: [4. etapa](../04_regras_e_dicionario/README.md) · [README principal](../../README.md) · Etapa 5 de 6

| | |
|---|---|
| **Notebook** | `notebooks/05_ia_descreve_classifica.ipynb` |
| **Você constrói** | `catalogo/dicionario.json` |
| **A prova** | `make conferir e=5` |

## 🎯 Por que esta etapa existe

O cientista espera uma semana por uma tabela porque ninguém sabe o que cada coluna quer dizer. A IA ajuda: para **cada coluna** de `gold_base_cliente`, ela gera uma **descrição** e uma **classificação** — `publico`, `interno` ou `sensivel`. A saída da IA neste repositório é **gravada e determinística** (a mesma em qualquer máquina); o porquê está em [docs/ia.md](../../docs/ia.md).

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Governança de Machine Learning importa!](https://www.youtube.com/shorts/tRqdzuiGugA) — corte rápido
- [Aula 02 - Governança de Dados](https://www.youtube.com/watch?v=SaSXiymcBUE)
- [Aula 03 - Ferramentas e metodologia para governança](https://www.youtube.com/watch?v=p-1COTAHoS4)
- [Texto para SQL usando Inteligência Artificial (LLM)](https://www.youtube.com/watch?v=fPJu9pHw4P8)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra **`05_ia_descreve_classifica.ipynb`** no JupyterLab (http://localhost:9388), na pasta `notebooks`.
2. Rode as células em ordem (`Shift + Enter`), **lendo o texto entre elas** — é ali que está a aula.
3. Preencha a célula **✋ Sua vez**. A célula seguinte grava o resultado no seu lago e a última roda a conferência.

## ✅ A prova

No notebook, a última célula chama `conferir(5)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=5
```

```text
Conferindo a etapa 5 - A IA descreve e classifica

  ✅ as 11 colunas tem descricao e classificacao

✅ Etapa 5 conferida.
```

A conferência olha o seu dicionário: toda coluna da base precisa de uma descrição e de uma classificação válida.

## 🧪 Experimente errar (recomendado)

Apague a entrada de uma coluna no `catalogo/dicionario.json` e rode a conferência: ela aponta exatamente a coluna que ficou sem descrição.

Desfaça (`Ctrl + Z` na célula), rode de novo e confira até voltar o ✅. A conferência não mexe no seu trabalho: pode repetir à vontade.

## ✍️ Sua vez

Na seção **✋ Sua vez**, monte o dicionário: uma entrada por coluna, com o tipo da tabela e a descrição e a classificação que a IA deu. São cerca de 10 minutos.

Para pensar: leia o que a IA respondeu e **marque as classificações que você acha erradas**. É o tema da etapa 6.

O notebook roda inteiro mesmo sem a célula **✋ Sua vez**, mas a etapa só passa com ela preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `... linhas, esperado ...` | Erro de contagem: reveja os filtros e as junções |
| `a chave ... se repete` | Uma junção multiplicou linhas; agregue antes de juntar |
| `ainda nao existe` | A célula «Sua vez» ficou em branco: preencha e rode o notebook até o fim |
| Quero refazer do zero | `make refazer e=5` apaga as tabelas desta etapa |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=5` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Rodei o notebook inteiro, sem erro
* [ ] `make conferir e=5` termina com **✅ Etapa 5 conferida**
* [ ] Preenchi a célula **Sua vez**


---

# ➡️ Continue em [trilha/06_a_pessoa_revisa/README.md](../06_a_pessoa_revisa/README.md)
