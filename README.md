# 🛰️ Liga Sudoers — Plataformas de Dados para Ciência de Dados

> 🗺️ **Na Jornada, este curso é «A semana de espera por uma tabela».** Você monta a plataforma que acaba com a espera: leva o dado cru à base de análise, barra o defeito e documenta cada coluna.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_ds_plataformas) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

> Parte da **Jornada de Dados**. Ambiente 100% Docker, autocontido: você não
> instala nada na máquina além do Docker. O processamento é em **Apache Spark**
> (modo local, dentro do container), e tudo o que você constrói fica num **lago**
> de arquivos Parquet, do bronze ao catálogo.

## A história

O cientista da Liga espera uma semana por uma tabela, porque ninguém sabe o que cada
coluna quer dizer. Nesta disciplina você monta a plataforma que acaba com essa espera:
leva o dado cru até uma base de análise em Spark, barra os defeitos com regras de
qualidade e documenta cada coluna — com a ajuda da IA e a revisão de uma pessoa.

## O que você vai precisar

* **Docker** e **Docker Compose v2** (o comando é `docker compose`, com espaço).
* **make** (no Linux e no Mac já vem; no Windows, vem pelo WSL — veja abaixo).
* **No Windows:** siga antes o guia [Preparando o Windows (WSL2)](docs/windows.md).
* Memória: o Spark cabe em **8 GB**. Disco: cerca de **3 GB** para as imagens da Jornada. Feche programas pesados.

## Instalar

Você vai precisar do Docker aberto. Só isso.

```bash
make verificar     # confere Docker, a porta e a memória ANTES de subir
make instalar      # baixa as ferramentas prontas da Jornada (só na primeira vez)
make subir         # liga tudo e deixa o ambiente pronto com os dados da Liga
make status        # onde eu parei?
```

Abra o JupyterLab em **http://localhost:9388**. Se a porta estiver ocupada, abra o
`.env` e troque `PORTA_JUPYTER`.

> Se um dia aparecer **"há versão nova"**, é porque a Jornada melhorou as ferramentas.
> Enquanto você estiver no meio de um desafio, nada muda. Quando quiser atualizar,
> feche os desafios abertos e rode `make atualizar`.

## A trilha (o passo a passo)

São **6 etapas**, todas contam para a nota do passo a passo. Cada uma tem um roteiro e um
notebook; ao fim de cada uma, `make conferir e=N`.

| Etapa | O que você constrói | A prova |
|---|---|---|
| 1. [As camadas](trilha/01_as_camadas/README.md) | bronze e silver (6 tabelas) | contagens exatas, conteúdo igual à referência |
| 2. [O primeiro job em Spark](trilha/02_primeiro_job_spark/README.md) | `gold_vendas_categoria` | faturamento e itens por categoria, conteúdo igual à referência |
| 3. [Preparar em escala](trilha/03_preparar_em_escala/README.md) | `gold_base_cliente` | uma linha por cliente, sem duplicata |
| 4. [Regras e dicionário](trilha/04_regras_e_dicionario/README.md) | lote aprovado e reprovado | os 12 defeitos plantados são barrados |
| 5. [A IA descreve e classifica](trilha/05_ia_descreve_classifica/README.md) | `catalogo/dicionario.json` | toda coluna tem descrição e classificação |
| 6. [A pessoa revisa](trilha/06_a_pessoa_revisa/README.md) | `catalogo/revisao.json` | o que a IA errou é corrigido, e o registro diz por quem |

Em cada etapa o notebook tem uma célula **✋ Sua vez**: é a parte que você escreve, e sem
ela a etapa não passa. Quem já tinha concluído uma etapa antes continua com ela concluída.

O seu placar: `make progresso`.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## Os chamados do dia a dia

Terminou a trilha? Os chamados são problemas de verdade, sem a causa dada:

```bash
make cenarios          # a lista dos chamados
make cenario c=j1      # abre o primeiro
make conferir c=j1     # resolveu?
make dica c=j1         # travou? uma dica
```

## Os comandos

| Comando | O que faz |
|---|---|
| `make verificar` | confere o ambiente antes de subir |
| `make subir` | sobe o JupyterLab e gera os dados |
| `make status` | onde eu parei? |
| `make conferir e=N` | confere a etapa N (1 a 6) |
| `make refazer e=N` | apaga as tabelas da etapa N para refazer |
| `make progresso` | o seu placar na trilha |
| `make cenario / dica / conferir c= / cenarios` | os chamados do dia a dia |
| `make derruba` | para o container (mantém o seu trabalho) |
| `make limpar` | para e remove o container e a rede deste projeto (as imagens da Jornada ficam) |

A lista completa está em [docs/comandos.md](docs/comandos.md). Dúvidas no
[FAQ](docs/faq.md); os termos no [glossário](docs/glossario.md).

## Como está organizado

```
trilha/        os roteiros das 6 etapas
notebooks/     os notebooks que você roda
liga/          as ferramentas (spark, conferir, progresso)
cenarios/      os chamados do dia a dia
dados/         origem (os CSV crus) e o seu lago em Parquet  (fora do git)
catalogo/      o dicionário e a revisão                      (fora do git)
docs/          Windows, comandos, FAQ, glossário e a IA
```

Os tokens de conhecimento, os prazos e a nota ficam na Jornada (o app). Este repositório só sabe da trilha
e dos chamados.

## 📺 Recursos complementares

Vídeos e aulas do canal **@TalkSudoers** que apoiam esta trilha. São opcionais:
cada etapa aponta os que casam com ela; abaixo ficam os cortes de apoio e o
material para aprofundar.

<!-- videos:inicio apoio -->
## 🎬 Cortes de apoio

Cortes rápidos sobre pipelines, qualidade, governança e IA nos dados.

**Plataformas e pipelines**

- [Dados  De Petróleo Bruto a Respostas Claras e Valiosas](https://www.youtube.com/shorts/bsXnOU8YJAs)
- [ETL ou ELT? A escolha certa faz diferença!](https://www.youtube.com/shorts/mx1U1QcI9pk)
- [Como Spark Processa Dados  Particionamento é Essencial!](https://www.youtube.com/shorts/0MiaV2wY-gg)
- [Data Mesh não é só uma moda](https://www.youtube.com/shorts/NBCD5AgqPBs)

**Qualidade e governança**

- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA)
- [Contrato de Dados  Evite Problemas e Colabore Melhor](https://www.youtube.com/shorts/34VocKcma38)
- [Governança de Machine Learning importa!](https://www.youtube.com/shorts/tRqdzuiGugA)
- [A importância do versionamento de dados](https://www.youtube.com/shorts/kWVAAT_fgEs)

**IA e dados**

- [Ética na IA: Um Desafio Necessário](https://www.youtube.com/shorts/iVVYSlzRfgQ)
- [Dados sintéticos são o futuro do teste de IA](https://www.youtube.com/shorts/dyS5cCTjBJE)
- [Feature Store está mudando o jogo no Machine Learning](https://www.youtube.com/shorts/jC7NVm31doc)
<!-- videos:fim apoio -->

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas do Curso Big Data para Engenheiro de Dados e da Jornada Engenheiro de Dados que não ficaram em nenhuma etapa da trilha.

**Data lake e zonas**

- [Zonas Data Lake](https://www.youtube.com/watch?v=LepiBOeFaIk)
- [Aula 11 - O dia a dia do engenheiro de dados](https://www.youtube.com/watch?v=GXz5BNzqZlQ)

**Do dado bruto à análise**

- [Capítulo 05 — A Indústria da Transformação: Do Petróleo ao SQL](https://medium.com/@aquino.vale/cap%C3%ADtulo-05-a-ind%C3%BAstria-da-transforma%C3%A7%C3%A3o-do-petr%C3%B3leo-ao-sql-fce91374c7b0) — artigo
- [Engenharia de Dados e sua importância nos dias atuais](https://medium.com/@aquino.vale/engenharia-de-dados-e-sua-import%C3%A2ncia-nos-dias-atuais-8a614d8c9302) — artigo
- [Why a Data Mart?](https://medium.com/@aquino.vale/why-a-data-mart-9fc79c5e6d60) — artigo

**Processamento em larga escala**

- [Um pouco sobre processamento massivo paralelo](https://medium.com/@aquino.vale/um-pouco-sobre-processamento-massivo-paralelo-5111ea82dfce) — artigo
- [Capítulo 3: O Grão, o Dado e a Máquina — A Nova Cadeia Produtiva Digital](https://medium.com/@aquino.vale/cap%C3%ADtulo-3-o-gr%C3%A3o-o-dado-e-a-m%C3%A1quina-a-nova-cadeia-produtiva-digital-8bac3aab6705) — artigo
<!-- videos:fim aprofundar -->
