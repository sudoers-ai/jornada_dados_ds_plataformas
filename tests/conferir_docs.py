# -*- coding: utf-8 -*-
"""
Confere a documentacao: links, comandos make, etapas e os notebooks.

Ferramenta de quem MANTEM o repositorio. Roda sem Docker e sem Spark:

    make testar-docs    (ou: python3 tests/conferir_docs.py)

O que e conferido:
  1. todo link relativo e toda imagem citada nos .md e nos notebooks existe;
  2. todo `make <alvo>` citado existe no Makefile;
  3. todo `e=<etapa>` citado e uma etapa da trilha (1 a 6);
  4. cada roteiro de etapa (trilha/NN_/README.md) tem `make conferir e=N` e uma secao "Sua vez";
  5. os notebooks estao SEM saida (o aluno os recebe limpos).
"""
import json
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros = []
IGNORAR = {".git", "saida", "dados", "catalogo", "chamados", "node_modules", ".ipynb_checkpoints", "__pycache__"}
N_ETAPAS = 6


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


def arquivos(ext):
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in IGNORAR]
        for n in nomes:
            if n.endswith(ext):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


def textos():
    for md in arquivos(".md"):
        yield md, ler(md)
    for nb in arquivos(".ipynb"):
        cel = json.loads(ler(nb))["cells"]
        yield nb, "\n".join("".join(c["source"]) for c in cel if c["cell_type"] == "markdown")


# 1. links -----------------------------------------------------------------
n_links = 0
for arq, texto in textos():
    sem_codigo = re.sub(r"```.*?```", "", texto, flags=re.S)
    for alvo in re.findall(r"\]\(([^)\s]+)", sem_codigo):
        if re.match(r"(https?|mailto):", alvo) or alvo.startswith("#"):
            continue
        caminho = unquote(alvo.split("#")[0])
        destino = os.path.normpath(os.path.join(RAIZ, os.path.dirname(arq), caminho))
        n_links += 1
        if not os.path.exists(destino):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))

# 2 e 3. make e etapas -----------------------------------------------------
_mkfiles = ["Makefile"] + [f for f in ("liga.mk",) if os.path.isfile(os.path.join(RAIZ, f))]
alvos_make = set()
for _mk in _mkfiles:
    alvos_make |= set(re.findall(r"^([a-zA-Z0-9_-]+):", ler(_mk), re.M))
n_make = 0
for arq, texto in textos():
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n`|]*)", texto):
        if alvo in ("command", "git"):
            continue
        n_make += 1
        if alvo not in alvos_make:
            erros.append("%s: `make %s` nao existe no Makefile" % (arq, alvo))
        for e in re.findall(r"\be=(\w+)", resto):
            if e == "N":
                continue
            if not (e.isdigit() and 1 <= int(e) <= N_ETAPAS):
                erros.append("%s: `make %s e=%s`: a trilha vai da etapa 1 a %d" % (arq, alvo, e, N_ETAPAS))

# 4. cada etapa tem conferir e Sua vez -------------------------------------
n_etapas = 0
for readme in sorted(arquivos(".md")):
    if not re.match(r"trilha/\d\d_.*README\.md$", readme):
        continue
    n_etapas += 1
    texto = ler(readme)
    if not re.search(r"make conferir e=\d", texto):
        erros.append("%s: falta o `make conferir e=N`" % readme)
    if not re.search(r"Sua vez", texto):
        erros.append("%s: falta a secao 'Sua vez'" % readme)
if n_etapas != N_ETAPAS:
    erros.append("achei %d roteiros de etapa em trilha/, esperado %d" % (n_etapas, N_ETAPAS))

# 5. notebooks sem saida ---------------------------------------------------
n_nb = 0
for nb in sorted(arquivos(".ipynb")):
    if not nb.startswith("notebooks" + os.sep):
        continue
    n_nb += 1
    rodadas = [c for c in json.loads(ler(nb))["cells"]
               if c["cell_type"] == "code" and (c.get("execution_count") or c.get("outputs"))]
    if rodadas:
        erros.append("%s: tem %d celula(s) com saida. O aluno recebe limpo (make notebooks)" % (nb, len(rodadas)))

# o gabarito da trilha fica so no repositorio privado de provas -----------
# a pasta gabarito/ existe so para os notebooks antigos do aluno: um aviso, sem resposta
_dir = os.path.join(RAIZ, "gabarito")
_sobra = sorted(set(os.listdir(_dir)) - {"__init__.py", "construir.py", "__pycache__"}) if os.path.isdir(_dir) else []
if _sobra:
    erros.append("gabarito/: so pode ter o aviso dos notebooks antigos, sobrou %s" % ", ".join(_sobra))
if "pyspark" in open(os.path.join(_dir, "construir.py"), encoding="utf-8").read():
    erros.append("gabarito/construir.py: e so o aviso dos notebooks antigos, sem codigo Spark")
for _raiz, _pastas, _nomes in os.walk(RAIZ):
    _pastas[:] = [p for p in _pastas
                  if p not in {".git", "__pycache__", "saida", "chamados", "node_modules", ".ipynb_checkpoints"}]
    for _n in _nomes:
        _rel = os.path.relpath(os.path.join(_raiz, _n), RAIZ)
        if _n.startswith("gabarito") or _rel == os.path.join("scripts", "gerar_referencia.py"):
            erros.append("%s: o gabarito fica so no repositorio privado de provas" % _rel)
        elif _n == "Makefile" or _n.endswith((".py", ".sh", ".md", ".txt", ".ipynb", ".yml", ".mk")):
            with open(os.path.join(_raiz, _n), encoding="utf-8", errors="replace") as _fh:
                if re.search(r"make +gabarit[o]", _fh.read()):
                    erros.append("%s: ainda oferece o atalho de gabarito" % _rel)
# os arquivos que o aluno ja tem ainda citam o atalho antigo: o Makefile responde
# com um aviso e nada mais. O bloco tem de ser exatamente este e o ultimo do
# arquivo (nada entra na receita); qualquer outra regra de gabarito reprova.
_AVISO = ('\n.PHONY: gabarito\ngabarito:\n'
          '\t@echo "O gabarito não vem com o curso. Travou? Leia o Travou? do README."\n')
with open(os.path.join(RAIZ, "Makefile"), encoding="utf-8") as _fh:
    _regras = _fh.read()
if not _regras.endswith(_AVISO):
    erros.append("Makefile: falta o aviso do atalho antigo, sem nada a mais, no fim do arquivo")
_regras = _regras.replace(_AVISO, "\n", 1)
for _mk in sorted(f for f in os.listdir(RAIZ) if f.endswith(".mk")):
    with open(os.path.join(RAIZ, _mk), encoding="utf-8") as _fh:
        _regras += "\n" + _fh.read()
if re.search(r"^(?!\t)[^#\n=]*gabarit[o][^\n=]*:", _regras, re.M):
    erros.append("Makefile: o alvo de gabarito voltou ao curso")

print("links: %d   comandos make: %d   roteiros: %d   notebooks: %d" % (n_links, n_make, n_etapas, n_nb))
if erros:
    for e in erros:
        print("%s❌%s %s" % (R, F, e))
    print("%s%d problema(s).%s" % (R, len(erros), F))
    sys.exit(1)
print("%s✅ Documentacao e notebooks consistentes.%s" % (V, F))
