# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O aluno usa só os comandos do README.

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:** quem pediu`, o que é "resolvido" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `modelo.py` | o arquivo do aluno, com o defeito: o `make cenario` copia para `chamados/<c>.py` |
| `cenario.py` | `abrir()`, `desfazer()` e `conferir(aberto_em)`, que devolve `[(ok, texto)]` |

O motor é `liga/cenarios.py` (Python, no container do Jupyter), o mesmo desenho do
`jornada_dados_modelagem_ds`. Um pré-requisito que falta vira `Recusa("o que fazer")`. O
estado fica em `.cenarios.json` e `chamados/`, os dois fora do git. Os chamados do Júnior
são de documentação e qualidade: trabalham sobre arquivos em `chamados/`, sem tocar no lago.

## As regras

* **Nenhum atalho resolve.** O `make gabarito` e o `make carregar` não fecham chamado.
* **Só vale com o chamado aberto:** o `conferir` recebe a hora em que o chamado abriu.
* **A conferência refaz a conta:** o `j1` lê a descrição e a classificação, o `j2` a lista
  de colunas, o `j3` roda a validação do aluno sobre o lote.
* **A última linha diz o que falta**, em português: é ela que a Jornada mostra.
* **O repositório não sabe de moedas.** O relógio, o preço das dicas e as moedas são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os nove chamados

| | O chamado | O que há por trás | Situação |
|---|---|---|---|
| 🟢 j1 | "O que quer dizer esta coluna?" | falta a descrição e a classificação de uma coluna | ✅ pronto |
| 🟢 j2 | "Esta lista pode ir para o parceiro?" | é preciso separar o que é público do que é pessoal | ✅ pronto |
| 🟢 j3 | "Um defeito passou pela validação" | falta a regra do valor positivo | ✅ pronto |
| 🟡 p1 | "A base tem cliente em dobro" | a dimensão de clientes não foi deduplicada | ✅ pronto |
| 🟡 p2 | "O total gasto não bate com os pedidos" | a junção com os itens repetiu o valor do pedido | ✅ pronto |
| 🟡 p3 | "O dicionário não bate com a base" | o dicionário saiu de sincronia com a tabela | ✅ pronto |
| 🔴 s1 | "A IA marcou um dado sensível como público" | não publicar a classificação da IA sem revisão humana | ✅ pronto |
| 🔴 s2 | "Até que valor um pedido é de verdade?" | escolher o limite de outlier (barrar o erro, não o cliente) | ✅ pronto |
| 🔴 s3 | "Guardar a base pronta ou calcular a cada consulta?" | materializar a gold compensa com muitas leituras | ✅ pronto |

Os nove chamados seguem a ordem `j1 j2 j3 p1 p2 p3 s1 s2 s3` do motor. O Júnior
documenta e verifica; o Pleno diagnostica; o Sênior decide, com o trade-off em número.

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py como solução, e as erradas (devem falhar)
```

O teste guarda e devolve o estado do aluno, e falha se o desfazer deixar sobra.
