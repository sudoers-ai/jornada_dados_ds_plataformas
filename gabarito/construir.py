# -*- coding: utf-8 -*-
"""
Os notebooks antigos do curso chamavam construir.construir_etapa(...). A resposta
pronta saiu do curso: agora cada etapa tem a célula «Sua vez». Este arquivo não
constrói nada; só explica como pegar o notebook novo sem perder o que você escreveu.
"""

NOTEBOOKS = {1: "01_as_camadas", 2: "02_primeiro_job_spark", 3: "03_preparar_em_escala",
             4: "04_regras_e_dicionario", 5: "05_ia_descreve_classifica", 6: "06_a_pessoa_revisa"}

AVISO = """Este é o notebook antigo. Agora quem monta a etapa é você, na célula «Sua vez» do notebook novo.

Para pegar o novo sem perder o que você escreveu, feche o notebook e, no terminal, na pasta
do curso, rode esta linha inteira:

  test ! -e notebooks/{nome}_meu.ipynb && cp notebooks/{nome}.ipynb notebooks/{nome}_meu.ipynb && git checkout -- notebooks/{nome}.ipynb && git pull

Ela guarda o seu notebook em notebooks/{nome}_meu.ipynb e só depois traz o novo. Se esse
arquivo já existir, nada é feito: troque o final _meu por outro nome. As suas tabelas e o
que você já concluiu continuam valendo."""


class NotebookAntigo(Exception):
    pass


def construir_etapa(spark=None, raiz=None, n=None):
    raise NotebookAntigo(AVISO.format(nome=NOTEBOOKS.get(n, "NOME_DO_NOTEBOOK")))


construir_ate = construir_etapa
