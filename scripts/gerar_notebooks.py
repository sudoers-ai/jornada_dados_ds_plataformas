# -*- coding: utf-8 -*-
"""
Gera os notebooks da trilha (notebooks/*.ipynb) a partir de scripts/notebooks/*.txt.
So para quem MANTEM o repositorio:

    make notebooks

Formato da fonte: blocos separados por linhas '=== md' e '=== code'. Uma
celula de codigo com a unica linha '@construir N' vira a chamada que constroi
as tabelas da etapa N a partir do gabarito (o mesmo que o make gabarito roda).
"""
import glob
import os

import nbformat

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CONSTRUIR = ("from gabarito import construir\n"
             "from liga.base import spark, LAGO\n"
             "construir.construir_etapa(spark(), LAGO, %s)\n"
             "print('etapa %s construida no lago dados/lakehouse/')")


def celulas(texto):
    tipo, buf = None, []
    for linha in texto.splitlines():
        if linha.strip() in ("=== md", "=== code"):
            if tipo:
                yield tipo, "\n".join(buf).strip("\n")
            tipo, buf = linha.strip()[4:], []
        else:
            buf.append(linha)
    if tipo:
        yield tipo, "\n".join(buf).strip("\n")


def main():
    os.makedirs(os.path.join(RAIZ, "notebooks"), exist_ok=True)
    for fonte in sorted(glob.glob(os.path.join(RAIZ, "scripts", "notebooks", "*.txt"))):
        nb = nbformat.v4.new_notebook()
        nb.metadata = {"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
                       "language_info": {"name": "python"}}
        with open(fonte, encoding="utf-8") as fh:
            for tipo, conteudo in celulas(fh.read()):
                if tipo == "md":
                    nb.cells.append(nbformat.v4.new_markdown_cell(conteudo))
                    continue
                if conteudo.startswith("@construir "):
                    n = conteudo.split(None, 1)[1].strip()
                    conteudo = CONSTRUIR % (n, n)
                nb.cells.append(nbformat.v4.new_code_cell(conteudo))
        saida = os.path.join(RAIZ, "notebooks", os.path.basename(fonte)[:-4] + ".ipynb")
        nbformat.write(nb, saida)
        print("  escrito:", os.path.relpath(saida, RAIZ), "(%d celulas)" % len(nb.cells))


if __name__ == "__main__":
    main()
