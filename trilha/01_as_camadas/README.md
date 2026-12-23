# 1️⃣ As camadas: do dado bruto à análise

> ⬅️ [README principal](../../README.md) · Etapa 1 de 6

| | |
|---|---|
| **Notebook** | `notebooks/01_as_camadas.ipynb` |
| **Você constrói** | `bronze_* e silver_* (6 tabelas)` |
| **A prova** | `make conferir e=1` |

## 🎯 Por que esta etapa existe

Toda plataforma de dados organiza o dado em **camadas**. O **bronze** guarda o arquivo como ele chegou (nada de conserto, para nunca perder o original). O **silver** arruma: tipa as colunas, fica com **uma versão por cliente** e tira os pedidos que ainda estão em rascunho. O **gold** (etapas 2 e 3) responde perguntas.

O dado cru traz duas armadilhas que voltam na trilha inteira:

1. **O cliente aparece duas vezes.** A Liga guarda o histórico de endereço: quem se mudou tem uma linha antiga e uma nova. São 540 linhas para 500 clientes.
2. **Nem todo pedido fechou.** Há pedidos em rascunho, que não entram na análise.

<!-- videos:inicio -->
## 🎬 Vídeos e artigos desta etapa

- [Dados  De Petróleo Bruto a Respostas Claras e Valiosas](https://www.youtube.com/shorts/bsXnOU8YJAs) — corte rápido
- [Aula 17 -  Data Lake vs  DW vs Lake House](https://www.youtube.com/watch?v=fypYvwFgwNQ)
- [Aula 08 -  Zonas  e Camada Medalhão](https://www.youtube.com/watch?v=U2IR65IFoRo)
- [Aula 12 - Formatos de Arquivos (Hudi, Delta, Iceberg)](https://www.youtube.com/watch?v=uqm6x2mjJuA)
- [Capítulo 05 — A Indústria da Transformação: Do Petróleo ao SQL](https://medium.com/@aquino.vale/cap%C3%ADtulo-05-a-ind%C3%BAstria-da-transforma%C3%A7%C3%A3o-do-petr%C3%B3leo-ao-sql-fce91374c7b0) — artigo
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra **`01_as_camadas.ipynb`** no JupyterLab (http://localhost:9388), na pasta `notebooks`.
2. Rode as células em ordem (`Shift + Enter`), **lendo o texto entre elas** — é ali que está a aula.
3. Preencha a célula **✋ Sua vez**. A célula seguinte grava o resultado no seu lago e a última roda a conferência.

## ✅ A prova

No notebook, a última célula chama `conferir(1)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=1
```

```text
Conferindo a etapa 1 - As camadas: do dado bruto à análise

  ✅ bronze_clientes: 540 linhas, conteudo igual a referencia
  ✅ bronze_pedidos: 5.000 linhas, conteudo igual a referencia
  ✅ bronze_itens: 14.976 linhas, conteudo igual a referencia
  ✅ silver_clientes: 500 linhas, conteudo igual a referencia
  ✅ silver_pedidos: 4.553 linhas, conteudo igual a referencia
  ✅ silver_itens: 13.612 linhas, conteudo igual a referencia

✅ Etapa 1 conferida.
```

A conferência compara a sua tabela com a **referência** da etapa: a contagem exata e o conteúdo, linha a linha. Como os dados têm semente fixa, a referência é a mesma em qualquer máquina.

## 🧪 Experimente errar (recomendado)

Na célula 1.2, veja que há clientes com duas linhas no bronze. Se o silver não deduplicar (ficar com as 540 linhas), a conferência aponta: `silver_clientes: 540 linhas, esperado 500`.

Desfaça (`Ctrl + Z` na célula), rode de novo e confira até voltar o ✅. A conferência não mexe no seu trabalho: pode repetir à vontade.

## ✍️ Sua vez

Na seção **✋ Sua vez**, monte o `silver_clientes`: uma linha por cliente (a versão mais recente), com os tipos certos e o e-mail vazio trocado por `desconhecido`. São cerca de 15 minutos.

Para pensar: antes de rodar a 1.4, **calcule de cabeça** quantas linhas o `silver_pedidos` deve ter: são 5.000 pedidos menos os que estão em rascunho.

O notebook roda inteiro mesmo sem a célula **✋ Sua vez**, mas a etapa só passa com ela preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `... linhas, esperado ...` | Erro de contagem: reveja os filtros e as junções |
| `a chave ... se repete` | Uma junção multiplicou linhas; agregue antes de juntar |
| `ainda nao existe` | A célula «Sua vez» ficou em branco: preencha e rode o notebook até o fim |
| Quero refazer do zero | `make refazer e=1` apaga as tabelas desta etapa |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=1` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Rodei o notebook inteiro, sem erro
* [ ] `make conferir e=1` termina com **✅ Etapa 1 conferida**
* [ ] Preenchi a célula **Sua vez**


---

# ➡️ Continue em [trilha/02_primeiro_job_spark/README.md](../02_primeiro_job_spark/README.md)
