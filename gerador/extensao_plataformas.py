# -*- coding: utf-8 -*-
"""
Extensao da disciplina de Plataformas de Dados sobre o MOMENTO da Liga.

Le o universo canonico do momento (500 pessoas, 5.000 pedidos, semente 42) com
gerador.momento e deriva, por cima, os arquivos CRUS que o aluno ingere (bronze),
mais o historico de endereco e o lote do dia com defeitos. Nunca altera uma linha
do momento. Semente fixa derivada de 42 e do nome do curso: os arquivos saem
IGUAIS em qualquer maquina, entao a conferencia por numeros exatos vale para todos.

So para quem MANTEM o repositorio (o make subir chama isto):

    python -m gerador.extensao_plataformas

Escreve, em dados/origem/, os arquivos crus (bronze):

    clientes.csv   o cadastro, com o historico de endereco (uma pessoa pode ter
                   duas linhas: a versao antiga e a de hoje)
    pedidos.csv    os pedidos (alguns ainda em rascunho, sem fechar; status e
                   canal sao atributos do curso, plantados aqui)
    itens.csv      os itens de cada pedido

E, em dados/lote/, um lote do dia com defeitos de proposito (etapa 4):

    pedidos_novos.csv   200 bons + 12 com defeito plantado
"""
import csv
import os
import random
from datetime import date, datetime, timedelta

from gerador.momento import ler_universo

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGEM = os.path.join(RAIZ, "dados", "origem")
LOTE = os.path.join(RAIZ, "dados", "lote")
HOJE = date(2026, 9, 1)            # o "hoje" do momento: a ultima data

# semente propria do curso, derivada de 42 e do nome (determinismo total)
SEMENTE = 42 + sum(ord(ch) for ch in "plataformas")

SEGMENTOS = ["varejo", "atacado", "assinatura"]
CANAIS = ["site", "app", "loja"]
STATUS = ["concluido"] * 7 + ["cancelado"] * 2 + ["rascunho"]   # ~10% rascunho, ~20% cancelado
# clientes plantados SEM nenhum pedido concluido: ficam de fora da base de analise
# (etapa 3). Mantem a licao "um cliente so entra na base se ja fechou um pedido".
SEM_CONCLUIDO = {101, 202, 303, 404, 500}
# UF/cidade antigos do historico de endereco (somem no silver, que fica com a atual)
UFS_ANTIGAS = ["SP", "MG", "RJ", "PR", "BA", "RS"]
CIDADES_ANTIGAS = {"SP": ["Campinas", "Santos"], "MG": ["Uberlandia", "Contagem"],
                   "RJ": ["Niteroi", "Petropolis"], "PR": ["Londrina", "Maringa"],
                   "BA": ["Feira de Santana", "Ilheus"], "RS": ["Pelotas", "Caxias"]}


def escrever(caminho, cabecalho, linhas):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(cabecalho)
        w.writerows(linhas)
    return len(linhas)


def gerar():
    universo = ler_universo()
    rnd = random.Random(SEMENTE)

    pessoas = universo.pessoas
    ids = [p["id"] for p in pessoas]

    # ---- clientes: uma linha por pessoa; algumas com uma versao antiga de endereco ----
    com_historico = set(rnd.sample(ids, 40))
    clientes = []
    for p in pessoas:
        cid = p["id"]
        nome, uf, cidade, cpf = p["nome"], p["uf"], p["cidade"], p["cpf"]
        email = "" if cid % 20 == 0 else p["email"]        # alguns sem e-mail (buraco no cadastro)
        seg = rnd.choice(SEGMENTOS)
        cad_atual = datetime.strptime(p["created_at"], "%Y-%m-%d").date()
        if cid in com_historico:
            uf_antiga = rnd.choice(UFS_ANTIGAS)
            cidade_antiga = rnd.choice(CIDADES_ANTIGAS[uf_antiga])
            cad_antiga = cad_atual - timedelta(days=rnd.randint(200, 900))
            clientes.append([cid, nome, cidade_antiga, uf_antiga, email, cpf, seg, cad_antiga.isoformat()])
        clientes.append([cid, nome, cidade, uf, email, cpf, seg, cad_atual.isoformat()])

    # ---- pedidos: um por pedido do momento; status e canal plantados ----
    pedidos = []
    for ped in universo.pedidos:
        status = rnd.choice(STATUS)
        canal = rnd.choice(CANAIS)
        if ped["id_pessoa"] in SEM_CONCLUIDO and status == "concluido":
            status = "cancelado"      # plantado: estes clientes nunca fecham pedido
        pedidos.append([ped["id"], ped["id_pessoa"], ped["dt_venda"], status, canal])

    # ---- itens: os itens do momento, com o nome do curso das colunas ----
    itens = []
    for it in universo.itens:
        itens.append([it["id_pedido"], it["produto"], it["categoria"], it["qtde"], round(it["valor_unit"], 2)])

    n1 = escrever(os.path.join(ORIGEM, "clientes.csv"),
                  ["cliente_id", "nome", "cidade", "uf", "email", "cpf", "segmento", "data_cadastro"], clientes)
    n2 = escrever(os.path.join(ORIGEM, "pedidos.csv"),
                  ["pedido_id", "cliente_id", "data_pedido", "status", "canal"], pedidos)
    n3 = escrever(os.path.join(ORIGEM, "itens.csv"),
                  ["pedido_id", "produto", "categoria", "quantidade", "preco_unitario"], itens)

    # ---- lote do dia, com defeitos plantados (etapa 4) ----
    # 200 pedidos "bons" + 12 "ruins" com um problema de qualidade cada.
    lote = []
    for i in range(1, 201):
        pid = 900000 + i
        cid = rnd.randint(1, len(ids))
        dt = HOJE + timedelta(days=rnd.randint(1, 5))
        lote.append([pid, cid, dt.isoformat(), rnd.choice(["concluido", "cancelado"]),
                     rnd.choice(CANAIS), round(rnd.uniform(20, 5000), 2)])
    ruins = [
        [9001, 0, "2026-09-03", "concluido", "site", 150.0],        # cliente_id inexistente (0)
        [9002, 15, "2026-09-03", "concluido", "site", -80.0],       # valor negativo
        [9003, 22, "2026-09-03", "entregue", "site", 300.0],        # status fora do dominio
        [9004, 31, "2026-13-40", "concluido", "app", 200.0],        # data impossivel
        [9005, 44, "2026-09-03", "concluido", "", 500.0],           # canal vazio
        [9006, 7, "2026-09-03", "concluido", "site", 0.0],          # valor zero
        [9007, 900001, "2026-09-03", "concluido", "loja", 90.0],    # cliente_id inexistente (alto)
        [9008, 58, "2025-01-01", "concluido", "site", 120.0],       # data no passado distante
        [9009, 61, "2026-09-03", "pendente", "app", 410.0],         # status fora do dominio
        [9010, 70, "2026-09-03", "concluido", "telefone", 230.0],   # canal fora do dominio
        [9011, 85, "", "concluido", "site", 310.0],                 # data vazia
        [9012, 92, "2026-09-03", "concluido", "site", 9999999.0],   # valor absurdo (outlier)
    ]
    lote.extend(ruins)
    n4 = escrever(os.path.join(LOTE, "pedidos_novos.csv"),
                  ["pedido_id", "cliente_id", "data_pedido", "status", "canal", "valor"], lote)

    print("clientes.csv: %d linhas (%d clientes, 40 com versao antiga)" % (n1, len(ids)))
    print("pedidos.csv:  %d linhas" % n2)
    print("itens.csv:    %d linhas" % n3)
    print("lote/pedidos_novos.csv: %d linhas (200 bons + 12 com defeito)" % n4)


if __name__ == "__main__":
    gerar()
