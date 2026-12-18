# -*- coding: utf-8 -*-
"""
Roda os notebooks da trilha, em ordem, do jeito que o aluno faria, e confere tudo.

Ferramenta de quem MANTEM o repositorio:

    make testar-trilha                     apaga o lago do aluno e roda tudo
    make testar-trilha args=--salvar       grava os notebooks executados em saida/

Os notebooks originais NAO sao alterados (o aluno os recebe sem saida).
Falha se qualquer celula der erro ou se alguma conferencia nao fechar.
"""
import glob
import os
import shutil
import sys
import time

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.base import R, V, F, C, LAGO, LAGO_REF, CATALOGO, CATALOGO_REF   # noqa: E402
from liga.conferir import ETAPAS, conferiu                                 # noqa: E402


def limpar():
    for p in (LAGO, LAGO_REF, CATALOGO, CATALOGO_REF):
        shutil.rmtree(p, ignore_errors=True)


def rodar(caminho, salvar):
    nome = os.path.basename(caminho)
    inicio = time.time()
    nb = nbformat.read(caminho, as_version=4)
    ep = ExecutePreprocessor(timeout=900, kernel_name="python3")
    try:
        ep.preprocess(nb, {"metadata": {"path": RAIZ}})
    except Exception as e:                      # noqa: BLE001
        print("%s❌ %s quebrou:%s\n%s" % (R, nome, F, str(e)[-1800:]))
        return False
    print("  %s✅%s %-32s %s(%.0fs)%s" % (V, F, nome, C, time.time() - inicio, F))
    if salvar:
        os.makedirs(os.path.join(RAIZ, "saida"), exist_ok=True)
        nbformat.write(nb, os.path.join(RAIZ, "saida", nome))
    return True


def main():
    salvar = "--salvar" in sys.argv
    # --so-reprova (prova publica): so confere que cada etapa REPROVA com nada
    # feito; nao roda os notebooks (nao revela a resposta pronta).
    if "--so-reprova" in sys.argv:
        print("Limpando o lago do aluno e a referencia...")
        limpar()
        erros = []
        for e in ETAPAS:
            if conferiu(e):
                erros.append("etapa %d passou com NADA feito (devia reprovar)" % e)
                print("  %s❌%s etapa %d passou sem nada feito" % (R, F, e))
            else:
                print("  %s✅%s etapa %d reprova com nada feito" % (V, F, e))
        print()
        if erros:
            print("%s❌ Trilha com problema(s).%s" % (R, F))
            return 1
        print("%s✅ Trilha: todas as etapas reprovam com nada feito.%s" % (V, F))
        return 0
    print("Limpando o lago do aluno e a referencia...")
    limpar()
    for caminho in sorted(glob.glob(os.path.join(RAIZ, "notebooks", "*.ipynb"))):
        if not rodar(caminho, salvar):
            return 1
    print()
    ok = conferiu("todas")
    print(("%s✅ Trilha executada e todas as etapas conferidas.%s" if ok
           else "%s❌ Alguma etapa nao conferiu.%s") % (V if ok else R, F))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
