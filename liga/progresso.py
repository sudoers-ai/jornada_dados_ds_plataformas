# -*- coding: utf-8 -*-
"""O seu placar na trilha:  make progresso  ou  progresso()"""
from liga.base import A, C, F, N, V
from liga.conferir import ETAPAS, conferiu


def progresso():
    feitas = 0
    print()
    print("%sO seu placar%s" % (N, F))
    print()
    for n, (nome, _) in ETAPAS.items():
        ok = conferiu(n)
        if ok:
            feitas += 1
            estado = "%s✅ conferida%s" % (V, F)
        else:
            estado = "%s⏳ a fazer%s" % (C, F)
        print("  Etapa %d  %-34s %s" % (n, nome, estado))
    total = len(ETAPAS)
    barra = "█" * feitas + "░" * (total - feitas)
    print()
    print("  %s  %d de %d etapas com prova concluidas" % (barra, feitas, total))
    if feitas == total:
        print("  %s🏁 Trilha completa. Siga para os chamados: make cenarios%s" % (V, F))
    print()


if __name__ == "__main__":
    progresso()
