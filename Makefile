# ==========================================================================
# Liga Sudoers - Plataformas de Dados para Ciencia de Dados - atalhos
#
#   make ajuda      lista tudo
#
# Dois atalhos acompanham a trilha inteira:
#   make status          onde eu parei?   (os entregaveis de cada etapa)
#   make conferir e=N    fiz certo?       (uma etapa, item por item)
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
NO_JUPYTER := $(DC) exec -T jupyter
PY    := $(NO_JUPYTER) python

# as pecas comuns da familia (imagens + momento): instalar, atualizar,
# restaurar-momento, conferir-momento, liga-momento-instalado.
# Esta disciplina NAO tem banco: o momento (o universo da Liga) vem imutavel
# na imagem liga-dados, num volume, e a extensao do curso so o le. Por isso o
# "banco" do liga.mk aponta para o servico liga-dados e o momento e lido/
# conferido por gerador.momento (dentro do container jupyter).
LIGA_SERVICO_BANCO := liga-dados
LIGA_VOLUME_BANCO  := momento
LIGA_CMD_MOMENTO   := $(NO_JUPYTER) python -m gerador.momento qual
LIGA_CMD_CONFERIR  := $(NO_JUPYTER) python -m gerador.momento conferir
include liga.mk

# os notebooks e as tabelas salvos ficam com o seu usuario
export UID := $(shell id -u)
export GID := $(shell id -g)

# o Spark precisa que o UID dos containers exista em /etc/passwd (no runner e
# 1001, fora da imagem): geramos ferramentas/.passwd e o montamos no compose.
$(shell RUNUID=$(UID) RUNGID=$(GID) bash scripts/passwd.sh 2>/dev/null)
$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
-include .env
PORTA_JUPYTER ?= 9388
export PORTA_JUPYTER

.PHONY: ajuda verificar instalar subir carregar status derruba limpar logs consertar diagnostico \
        jupyter conferir progresso refazer rodar notebooks testar-trilha \
        conferir-docs testar-docs testar-sem-solucao testar-com-solucao \
        cenario dica cenarios testar-cenarios

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Plataformas de Dados para Ciencia de Dados"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Etapas do make conferir e=N: 1 as camadas, 2 primeiro job Spark,"
	@echo "  3 preparar em escala, 4 regras e dicionario, 5 a IA descreve, 6 a pessoa revisa"
	@echo "  Chamados do dia a dia (depois da trilha): make cenarios"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, porta e memoria ANTES de subir
	@bash scripts/verificar.sh

subir: .liga.lock liga-aviso  ## sobe o JupyterLab com Spark e gera os dados na primeira vez
	$(DC) up -d
	@echo "aguardando o container ficar pronto..."
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh
	@echo ""
	@echo "  Tudo no ar. Abra o JupyterLab: http://localhost:$(PORTA_JUPYTER)"
	@echo "  Primeira vez? Comece em trilha/01_as_camadas/README.md"
	@echo "  Voltando?     make status mostra onde voce parou"
	@echo ""

carregar:    ## (re)gera os dados de origem (args=--limpar apaga o lago e refaz)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh $(args)

status:      ## onde eu parei? os entregaveis de cada etapa
	@bash scripts/status.sh

derruba:     ## para o container (MANTEM os dados e o seu trabalho)
	$(DC) down

limpar:      ## para tudo e APAGA o ambiente deste projeto (o seu trabalho na pasta fica)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs do JupyterLab
	$(DC) logs -f jupyter

consertar:   ## recria o container (NAO apaga os dados)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

jupyter:     ## mostra o endereco do JupyterLab
	@echo "  http://localhost:$(PORTA_JUPYTER)"

# ---------------------------------------------------------------- provas
conferir:    ## fiz certo? uma etapa (e=3) ou um chamado (c=j1); sem nada, todas
	@bash scripts/esperar.sh
	@if [ -n "$(e)" ]; then \
	   $(PY) -m liga.conferir "$(e)"; \
	 elif [ -n "$(c)" ]; then \
	   bash scripts/cenario.sh conferir "$(c)"; \
	 else \
	   $(PY) -m liga.conferir; \
	 fi

progresso:   ## o seu placar: o que ja esta pronto na trilha
	@bash scripts/esperar.sh
	@$(PY) -m liga.progresso

refazer:     ## apaga as tabelas de uma etapa para refazer (make refazer e=3)
	@test -n "$(e)" || (echo "uso: make refazer e=<etapa>" && exit 1)
	@$(PY) -m liga.refazer "$(e)"

rodar:       ## roda um arquivo .py no container (make rodar f=chamados/j1.py)
	@test -n "$(f)" || (echo "uso: make rodar f=caminho/do/arquivo.py" && exit 1)
	@bash scripts/esperar.sh && $(PY) "$(f)"

# ---------------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/cenario.sh abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@bash scripts/cenario.sh dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@bash scripts/cenario.sh listar

# ---------------------------------------------------------------- manutencao
notebooks:      ## (manutencao) gera os notebooks a partir de scripts/notebooks/*.txt
	@$(PY) scripts/gerar_notebooks.py

testar-trilha:  ## (manutencao) args=--so-reprova roda os notebooks como vem, sem preencher nada
	@$(NO_JUPYTER) python tests/testar_trilha.py $(args)

conferir-docs:  ## (manutencao) confere links, comandos make e etapas da documentacao
	@python3 tests/conferir_docs.py

testar-docs:    ## (manutencao) sentinela da familia + links, comandos make e etapas da documentacao
	@python3 checar_familia.py
	@python3 tests/conferir_docs.py
	@python3 tests/test_aviso_gabarito.py
	@python3 tests/test_arquivos_do_aluno.py
	@python3 tests/test_recusa.py
	@$(MAKE) --no-print-directory conferir-videos

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(NO_JUPYTER) python tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r

# -------------------------------------------------------- provas (publico/privado)
testar-sem-solucao: ## (prova publica) etapas e chamados reprovam sem nada feito + docs
	@[ "$$CI" = "true" ] || [ "$$SIM" = "1" ] || { \
	  echo ""; \
	  echo "  Este teste apaga o seu trabalho: o seu lago (dados/lakehouse, dados/lakehouse_ref)"; \
	  echo "  e o seu catálogo (catalogo/)."; \
	  echo "  Para rodar mesmo assim: SIM=1 make testar-sem-solucao"; \
	  echo ""; exit 1; }
	@$(MAKE) --no-print-directory subir
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python tests/testar_conferencia.py
	@$(NO_JUPYTER) python tests/testar_trilha.py --so-reprova
	@$(NO_JUPYTER) python tests/testar_cenarios.py
	@$(MAKE) --no-print-directory testar-docs

tem-solucao:
	@test -n "$(SOLUCOES)" || (echo "uso: make testar-com-solucao SOLUCOES=<pasta das solucoes>" && exit 1)
	@test -d "$(SOLUCOES)" || { echo "  A pasta das solucoes nao existe: $(SOLUCOES)"; exit 1; }
	@test -f "$(SOLUCOES)/trilha/liga/gabarito.py" || { echo "  Falta a solucao da trilha: $(SOLUCOES)/trilha/liga/gabarito.py"; exit 1; }

testar-com-solucao: tem-solucao subir ## (prova privada) a trilha passa e as solucoes dos chamados aprovam (SOLUCOES=<pasta>)
	@bash scripts/esperar.sh
	@bash scripts/trilha_privada.sh "$(SOLUCOES)" $(NO_JUPYTER) python tests/testar_trilha.py
	@rm -rf saida/solucoes; mkdir -p saida && cp -r "$(SOLUCOES)" saida/solucoes
	@$(NO_JUPYTER) python tests/testar_cenarios.py --solucoes saida/solucoes; r=$$?; rm -rf saida/solucoes; exit $$r

# atalho antigo, ainda citado em arquivos que o aluno ja tem: so avisa. Fica por ultimo.
.PHONY: gabarito
gabarito:
	@echo "O gabarito não vem com o curso. Travou? Leia o Travou? do README."
