# -*- coding: utf-8 -*-
"""
Aplica a RESPOSTA pronta de uma etapa, quando voce travar:

    make gabarito e=3        constroi as tabelas da etapa 3 no seu lago
    make gabarito            constroi todas as etapas, em ordem

Roda o mesmo codigo dos notebooks (gabarito/construir.py) no seu lago
(dados/lakehouse/) e confere. Nao apaga as outras tabelas.
"""
import sys

from gabarito import construir
from liga.base import LAGO, C, F, R, V, spark
from liga.conferir import ETAPAS, conferiu


def aplicar(n=None):
    if n in (None, "", "todas"):
        ok = True
        for e in ETAPAS:
            ok = aplicar(e) and ok
        return ok
    n = int(n)
    if n not in ETAPAS:
        print("%s❌ Nao conheco a etapa '%s'.%s As da trilha: %s" % (R, n, F, ", ".join(map(str, ETAPAS))))
        return False
    construir.construir_etapa(spark(), LAGO, n)
    print("%s✅ etapa %d construida a partir do gabarito%s" % (V, n, F))
    return conferiu(n, silencioso=False)


def main(args):
    return 0 if aplicar(args[0] if args else "todas") else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
