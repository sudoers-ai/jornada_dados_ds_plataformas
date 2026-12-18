# -*- coding: utf-8 -*-
"""
Onde eu parei?  make status  ->  python -m liga.trilha status

Mostra, por etapa, se os entregaveis ja existem no lago (uma checagem rapida,
so de arquivos) e qual e a proxima. O detalhe item por item e o make conferir e=N.
"""
import glob
import os
import sys

from liga.base import A, C, F, N, V, CATALOGO, LAGO, RAIZ, tem
from liga.conferir import ETAPAS

JUPYTER = "http://localhost:%s" % (os.getenv("PORTA_JUPYTER") or "9388")


def roteiro(n):
    achados = sorted(glob.glob(os.path.join(RAIZ, "trilha", "%02d_*" % n, "README.md")))
    return os.path.relpath(achados[0], RAIZ) if achados else "trilha/"


def entregue(n):
    nome, tabelas = ETAPAS[n]
    if n == 5:
        return os.path.isfile(os.path.join(CATALOGO, "dicionario.json"))
    if n == 6:
        return os.path.isfile(os.path.join(CATALOGO, "revisao.json"))
    return all(tem(t, LAGO) for t in tabelas)


def status():
    print()
    feita = {}
    for n, (nome, _) in ETAPAS.items():
        feita[n] = entregue(n)
        marca = "%s✅%s" % (V, F) if feita[n] else "%s⬜%s" % (C, F)
        print("  %s%d %-28s%s  %s %s" % (N, n, nome, F, marca,
              "entregue (confira: make conferir e=%d)" % n if feita[n] else "a fazer"))
    print()
    proxima = next((n for n in ETAPAS if not feita[n]), None)
    if proxima is None:
        print("  %s🏁 Trilha construida.%s Confira tudo: make conferir   ·   chamados: make cenarios" % (V, F))
    else:
        print("  %s➡️  Continue na etapa %d - %s%s" % (N, proxima, ETAPAS[proxima][0], F))
        print("     roteiro:  %s" % roteiro(proxima))
        print("     JupyterLab: %s" % JUPYTER)
    print("  %sO detalhe de uma etapa: make conferir e=N   (de 1 a %d)%s" % (C, max(ETAPAS), F))
    print()
    return 0


def main(args):
    if args[:1] == ["status"]:
        return status()
    print("uso: python -m liga.trilha status")
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
