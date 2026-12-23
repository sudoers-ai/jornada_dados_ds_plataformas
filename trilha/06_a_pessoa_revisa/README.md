# 6️⃣ A pessoa revisa

> ⬅️ Anterior: [5. etapa](../05_ia_descreve_classifica/README.md) · [README principal](../../README.md) · Etapa 6 de 6

| | |
|---|---|
| **Notebook** | `notebooks/06_a_pessoa_revisa.ipynb` |
| **Você constrói** | `catalogo/revisao.json` |
| **A prova** | `make conferir e=6` |

## 🎯 Por que esta etapa existe

A IA **erra**. Nesta base ela deixou passar classificação errada, e dado pessoal mal classificado vaza. A revisão humana corrige, e o registro diz **por quem**. É o limite do uso de IA em metadados: ela propõe, a pessoa decide e assina.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Ética na IA: Um Desafio Necessário](https://www.youtube.com/shorts/iVVYSlzRfgQ) — corte rápido
- [Aula 02 - Governança de Dados](https://www.youtube.com/watch?v=SaSXiymcBUE)
- [Aula 03 - Ferramentas e metodologia para governança](https://www.youtube.com/watch?v=p-1COTAHoS4)
- [Texto para SQL usando Inteligência Artificial (LLM)](https://www.youtube.com/watch?v=fPJu9pHw4P8)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra **`06_a_pessoa_revisa.ipynb`** no JupyterLab (http://localhost:9388), na pasta `notebooks`.
2. Rode as células em ordem (`Shift + Enter`), **lendo o texto entre elas** — é ali que está a aula.
3. Preencha a célula **✋ Sua vez**. A célula seguinte grava o resultado no seu lago e a última roda a conferência.

## ✅ A prova

No notebook, a última célula chama `conferir(6)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=6
```

```text
Conferindo a etapa 6 - A pessoa revisa

  ✅ as colunas que a IA errou (...) foram corrigidas
  ✅ o registro mostra por quem cada correcao foi feita

✅ Etapa 6 conferida.
```

A conferência olha o seu dicionário revisado e o registro: o que a IA errou tem de estar corrigido, com o nome de quem corrigiu.

## 🧪 Experimente errar (recomendado)

Tire o `revisado_por` de uma correção no `catalogo/revisao.json` e rode: a conferência avisa que a revisão não diz quem corrigiu.

Desfaça (`Ctrl + Z` na célula), rode de novo e confira até voltar o ✅. A conferência não mexe no seu trabalho: pode repetir à vontade.

## ✍️ Sua vez

Na seção **✋ Sua vez**, leia cada classificação, escreva em `correcoes` as que a IA errou, com a classificação certa, e ponha o seu nome em `revisor`. São cerca de 10 minutos.

O notebook roda inteiro mesmo sem a célula **✋ Sua vez**, mas a etapa só passa com ela preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `... linhas, esperado ...` | Erro de contagem: reveja os filtros e as junções |
| `a chave ... se repete` | Uma junção multiplicou linhas; agregue antes de juntar |
| `classificacao errada` ou `revisao.json nao existe` | Preencha a célula «Sua vez» e rode o notebook até o fim |
| Quero refazer do zero | `make refazer e=6` apaga as tabelas desta etapa |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=6` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Rodei o notebook inteiro, sem erro
* [ ] `make conferir e=6` termina com **✅ Etapa 6 conferida**
* [ ] Preenchi a célula **Sua vez**


---

# 🏁 Trilha completa

Você construiu a plataforma inteira, do bronze ao catálogo revisado. Agora são os chamados do dia a dia: `make cenarios`.
