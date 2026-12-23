# -*- coding: utf-8 -*-
"""
Os arquivos que o aluno preenche ficam iguais aos que ele ja tem. Qualquer
mudanca neles (mesmo num comentario) faz o "git pull" de quem ja preencheu ser
abortado, e quem descarta o arquivo para atualizar perde o que escreveu.

    python3 tests/test_arquivos_do_aluno.py
"""
import os
import subprocess

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# arquivo -> objeto git da versao que os alunos ja tem
ARQUIVOS = {
    "notebooks/01_as_camadas.ipynb": "87e560f12a0106fa55b728e379a1f1abcd6b2e9a",
    "notebooks/02_primeiro_job_spark.ipynb": "1806799ba0353358dc451a6f82668a983cd2a752",
    "notebooks/03_preparar_em_escala.ipynb": "fa27b267941659952384cd8f59b72c41dfb83192",
    "notebooks/04_regras_e_dicionario.ipynb": "1ccaf3e0650353d444273f4d68dae3ece8c47a04",
    "notebooks/05_ia_descreve_classifica.ipynb": "2c01632e5453f64ff982ad3dbb2a58d0158ff73d",
    "notebooks/06_a_pessoa_revisa.ipynb": "d0025b5e1ca802ccacc4aec864bc01e4d595247d",
}


def git(*args):
    return subprocess.run(["git", "-C", RAIZ] + list(args), stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, universal_newlines=True)


def test_arquivos_do_aluno_nao_mudam():
    if not os.path.exists(os.path.join(RAIZ, ".git")):
        print("sem .git: nada a conferir")
        return
    mudados = [f for f, blob in sorted(ARQUIVOS.items())
               if git("rev-parse", ":" + f).stdout.strip() != blob]
    assert not mudados, ("mudou arquivo que o aluno preenche (o git pull de quem ja "
                         "preencheu aborta): " + ", ".join(mudados))


if __name__ == "__main__":
    try:
        test_arquivos_do_aluno_nao_mudam()
    except AssertionError as e:
        print("❌ %s" % e)
        raise SystemExit(1)
    print("✅ os arquivos que o aluno preenche continuam como ele os tem")
