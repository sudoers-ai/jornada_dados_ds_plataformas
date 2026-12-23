# -*- coding: utf-8 -*-
"""
Roda os notebooks da trilha, em ordem. Ferramenta de quem MANTEM o repositorio:

    make testar-trilha args=--so-reprova    (publico) roda os notebooks como vem:
                                            nenhuma etapa pode passar
    make testar-com-solucao SOLUCOES=<pasta>  roda com a «Sua vez» preenchida
                                            (liga/gabarito.py, sobreposto por
                                            scripts/trilha_privada.sh)
    args=--gerar-referencia                 regrava liga/referencia.json (tambem
                                            com scripts/trilha_privada.sh)

Apaga o lago e o catalogo do aluno antes. Os notebooks originais NAO sao
alterados. Falha se qualquer celula der erro ou se alguma conferencia nao fechar.
"""
import os
import shutil
import subprocess
import sys
import time

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.base import R, V, F, C, LAGO, LAGO_REF, CATALOGO, CATALOGO_REF   # noqa: E402
from liga.conferir import ETAPAS, NOTEBOOK, conferiu                       # noqa: E402


def limpar():
    for p in (LAGO, LAGO_REF, CATALOGO, CATALOGO_REF):
        shutil.rmtree(p, ignore_errors=True)


def rodar(n):
    """Roda o notebook como vem (nada preenchido), so na memoria."""
    nb = nbformat.read(os.path.join(RAIZ, "notebooks", NOTEBOOK[n] + ".ipynb"), as_version=4)
    if not any(c.cell_type == "code" and c.source.startswith("# ✋ SUA VEZ") for c in nb.cells):
        print("  %s❌%s etapa %d: sem a celula «Sua vez»" % (R, F, n))
        return False
    try:
        ExecutePreprocessor(timeout=900, kernel_name="python3").preprocess(nb, {"metadata": {"path": RAIZ}})
    except Exception as e:                      # noqa: BLE001
        print("%s❌ %s quebrou:%s\n%s" % (R, NOTEBOOK[n], F, str(e)[-1800:]))
        return False
    return True


def so_reprova():
    erros = 0
    for n in ETAPAS:
        if conferiu(n) or not rodar(n) or conferiu(n):
            erros += 1
            print("  %s❌%s etapa %d: passou sem a «Sua vez», ou o notebook deu erro" % (R, F, n))
        else:
            print("  %s✅%s etapa %d reprova como vem" % (V, F, n))
    print()
    if erros:
        print("%s❌ Trilha com problema(s).%s" % (R, F))
        return 1
    print("%s✅ Trilha: todas as etapas reprovam como vem.%s" % (V, F))
    return 0


def com_solucao(gabarito):
    for n in ETAPAS:
        if conferiu(n):
            print("%s❌ a etapa %d passa antes de a «Sua vez» ser preenchida%s" % (R, n, F))
            return 1
        inicio = time.time()
        if not gabarito.executar(n):
            return 1
        print("  %s✅%s %-32s %s(%.0fs)%s" % (V, F, NOTEBOOK[n], C, time.time() - inicio, F), flush=True)
    print()
    ok = conferiu("todas", silencioso=False)
    print(("%s✅ Trilha executada e todas as etapas conferidas.%s" if ok
           else "%s❌ Alguma etapa nao conferiu.%s") % (V if ok else R, F))
    return 0 if ok else 1


def main():
    if "--gerar-referencia" in sys.argv:
        return subprocess.call([sys.executable, os.path.join(RAIZ, "scripts", "gerar_referencia.py")])
    gabarito = None
    if "--so-reprova" not in sys.argv:
        try:                    # antes de apagar qualquer coisa do aluno
            from liga import gabarito
        except ImportError:
            print("%s❌ sem as respostas nao ha como rodar a trilha completa: use --so-reprova%s" % (R, F))
            return 1
    print("Limpando o lago do aluno e a referencia...")
    limpar()
    return so_reprova() if "--so-reprova" in sys.argv else com_solucao(gabarito)


if __name__ == "__main__":
    raise SystemExit(main())
