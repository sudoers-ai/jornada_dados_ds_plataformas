# -*- coding: utf-8 -*-
"""Apaga as tabelas de uma etapa, para refazer do zero:  make refazer e=3"""
import os
import shutil
import sys

from liga.base import A, C, F, R, V, CATALOGO, LAGO, caminho
from liga.conferir import ETAPAS


def refazer(n):
    n = int(n)
    if n not in ETAPAS:
        print("%s❌ etapa '%s' nao existe%s" % (R, n, F))
        return 1
    nome, tabelas = ETAPAS[n]
    if n in (5, 6):
        arq = {5: "dicionario.json", 6: "revisao.json"}[n]
        p = os.path.join(CATALOGO, arq)
        if os.path.isfile(p):
            os.remove(p)
    else:
        for t in tabelas:
            p = caminho(LAGO, t)
            if os.path.isdir(p):
                shutil.rmtree(p)
    print("%s✅ etapa %d apagada do seu lago. Refaca no notebook.%s" % (V, n, F))
    return 0


if __name__ == "__main__":
    raise SystemExit(refazer(sys.argv[1] if len(sys.argv) > 1 else ""))
