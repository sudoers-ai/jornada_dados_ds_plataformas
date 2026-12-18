# 🛠️ Todos os comandos

> ⬅️ [README principal](../README.md)

Todo `make` corresponde a comandos `docker` por baixo. Você não precisa decorar nada:
`make ajuda` lista tudo.

## Ambiente

| Comando | O que faz |
|---|---|
| `make verificar` | confere Docker, a porta e a memória ANTES de subir |
| `make subir` | sobe o JupyterLab com Spark e gera os dados na primeira vez |
| `make status` | onde eu parei? os entregáveis de cada etapa |
| `make carregar` | (re)gera os dados de origem (`args=--limpar` apaga o lago e refaz) |
| `make derruba` | para o container (mantém os dados e o seu trabalho) |
| `make consertar` | recria o container sem apagar os dados |
| `make limpar` | remove o container e a imagem deste projeto |
| `make logs` | segue os logs do JupyterLab |
| `make diagnostico` | junta tudo que o instrutor precisa para te ajudar |

## Trilha

| Comando | O que faz |
|---|---|
| `make conferir e=N` | confere a etapa N (1 a 6), item por item |
| `make conferir` | confere todas as etapas |
| `make gabarito e=N` | aplica a resposta pronta da etapa N |
| `make refazer e=N` | apaga as tabelas da etapa N para refazer |
| `make progresso` | o seu placar na trilha |

## Chamados do dia a dia

| Comando | O que faz |
|---|---|
| `make cenarios` | a lista dos chamados |
| `make cenario c=j1` | abre o chamado j1 (`c=0` desfaz os abertos) |
| `make dica c=j1` | a próxima dica |
| `make conferir c=j1` | resolveu? |

## Manutenção (de quem mantém o repositório)

| Comando | O que faz |
|---|---|
| `make notebooks` | gera os notebooks a partir de `scripts/notebooks/*.txt` |
| `make testar-trilha` | roda os notebooks, em ordem, e confere tudo |
| `make testar-docs` | confere links, comandos e etapas da documentação |
| `make testar-cenarios` | abre, reprova e desfaz cada chamado (`s=PASTA` testa as soluções) |
