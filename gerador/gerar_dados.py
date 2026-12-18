# -*- coding: utf-8 -*-
"""
Gera os dados da Liga Sudoers para a disciplina de Plataformas de Dados.

Semente fixa: os arquivos saem IGUAIS em qualquer maquina, entao a conferencia
por numeros exatos vale para todos. So para quem MANTEM o repositorio:

    python -m gerador.gerar_dados

Escreve, em dados/origem/, os arquivos CRUS que o aluno ingere (bronze):

    clientes.csv   o cadastro, com o historico de endereco (uma pessoa pode
                   ter duas linhas: a versao antiga e a de hoje)
    pedidos.csv    os pedidos (alguns ainda em rascunho, sem fechar)
    itens.csv      os itens de cada pedido

E, em dados/lote/, um lote com defeitos de proposito (etapa 4 e o chamado j3):

    pedidos_novos.csv   o lote do dia, com problemas plantados (lote_ok e lote_ruim)
"""
import csv
import os
import random
from datetime import date, timedelta

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGEM = os.path.join(RAIZ, "dados", "origem")
LOTE = os.path.join(RAIZ, "dados", "lote")
HOJE = date(2026, 9, 1)            # o "hoje" do conjunto: a ultima data

N_CLIENTES = 300
N_PEDIDOS = 2000
SEMENTE = 42

UFS = ["SP", "SP", "SP", "MG", "MG", "RJ"]        # SP mais pesado
CIDADES = {"SP": ["Sao Paulo", "Campinas", "Santos", "Guarulhos"],
           "MG": ["Belo Horizonte", "Uberlandia", "Contagem"],
           "RJ": ["Rio de Janeiro", "Niteroi", "Petropolis"]}
SEGMENTOS = ["varejo", "atacado", "assinatura"]
STATUS = ["concluido"] * 7 + ["cancelado"] * 2 + ["rascunho"]   # ~10% rascunho, ~20% cancelado
CANAIS = ["site", "app", "loja"]
CATEGORIAS = {"perifericos": (40, 350), "monitores": (600, 2200), "notebooks": (2500, 9000),
              "cabos": (15, 90), "cadeiras": (400, 1800), "software": (50, 600)}
PRODUTOS = {"perifericos": ["teclado mecanico", "mouse gamer", "headset"],
            "monitores": ["monitor 24", "monitor 27", "monitor ultrawide"],
            "notebooks": ["notebook basico", "notebook pro", "workstation"],
            "cabos": ["cabo hdmi", "cabo usb-c", "adaptador"],
            "cadeiras": ["cadeira office", "cadeira gamer"],
            "software": ["licenca office", "antivirus", "ide pro"]}
NOMES = ["Ana", "Bruno", "Carla", "Diego", "Elisa", "Felipe", "Gabi", "Heitor", "Igor", "Julia",
         "Karina", "Lucas", "Marina", "Nestor", "Olivia", "Paulo", "Queila", "Ravi", "Sofia", "Tiago"]
SOBRENOMES = ["Alves", "Barros", "Costa", "Dias", "Esteves", "Farias", "Gomes", "Horta", "Ibrahim",
              "Jardim", "Klein", "Lima", "Moraes", "Nunes", "Oliveira", "Pires", "Rocha", "Souza"]


def cpf(n):
    """Um CPF ficticio e deterministico (nao e um CPF real)."""
    base = "%09d" % (n * 393829 % 10 ** 9)
    return "%s.%s.%s-%02d" % (base[0:3], base[3:6], base[6:9], n * 7 % 100)


def escrever(caminho, cabecalho, linhas):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(cabecalho)
        w.writerows(linhas)
    return len(linhas)


def gerar():
    rnd = random.Random(SEMENTE)

    # ---- clientes: 300 pessoas; 40 delas com uma versao antiga de endereco ----
    clientes, atual = [], {}
    com_historico = set(rnd.sample(range(1, N_CLIENTES + 1), 40))
    for cid in range(1, N_CLIENTES + 1):
        nome = "%s %s" % (rnd.choice(NOMES), rnd.choice(SOBRENOMES))
        uf = rnd.choice(UFS)
        cidade = rnd.choice(CIDADES[uf])
        seg = rnd.choice(SEGMENTOS)
        email = "%s%d@exemplo.com" % (nome.split()[0].lower(), cid)
        if cid % 20 == 0:
            email = ""                       # alguns sem e-mail (buraco no cadastro)
        cad_atual = HOJE - timedelta(days=rnd.randint(30, 600))
        if cid in com_historico:
            uf_antiga = rnd.choice(UFS)
            cidade_antiga = rnd.choice(CIDADES[uf_antiga])
            cad_antiga = cad_atual - timedelta(days=rnd.randint(200, 900))
            clientes.append([cid, nome, cidade_antiga, uf_antiga, email, cpf(cid), seg, cad_antiga.isoformat()])
        clientes.append([cid, nome, cidade, uf, email, cpf(cid), seg, cad_atual.isoformat()])
        atual[cid] = (uf, cidade)

    # ---- pedidos: 2000; cada um de um cliente, entre jan e set de 2026 ----
    pedidos = []
    for pid in range(1, N_PEDIDOS + 1):
        cid = rnd.randint(1, N_CLIENTES)
        dias = rnd.randint(0, 243)                      # 2026-01-01 .. 2026-09-01
        dt = date(2026, 1, 1) + timedelta(days=dias)
        status = rnd.choice(STATUS)
        canal = rnd.choice(CANAIS)
        pedidos.append([pid, cid, dt.isoformat(), status, canal])

    # ---- itens: 1 a 4 por pedido ----
    itens = []
    for pid, cid, dt, status, canal in pedidos:
        for _ in range(rnd.randint(1, 4)):
            cat = rnd.choice(list(CATEGORIAS))
            prod = rnd.choice(PRODUTOS[cat])
            lo, hi = CATEGORIAS[cat]
            preco = round(rnd.uniform(lo, hi), 2)
            qtd = rnd.randint(1, 5)
            itens.append([pid, prod, cat, qtd, preco])

    n1 = escrever(os.path.join(ORIGEM, "clientes.csv"),
                  ["cliente_id", "nome", "cidade", "uf", "email", "cpf", "segmento", "data_cadastro"], clientes)
    n2 = escrever(os.path.join(ORIGEM, "pedidos.csv"),
                  ["pedido_id", "cliente_id", "data_pedido", "status", "canal"], pedidos)
    n3 = escrever(os.path.join(ORIGEM, "itens.csv"),
                  ["pedido_id", "produto", "categoria", "quantidade", "preco_unitario"], itens)

    # ---- lote do dia, com defeitos plantados (etapa 4 e chamado) ----
    # 200 pedidos "bons" + 12 "ruins" com um problema de qualidade cada.
    lote = []
    for i in range(1, 201):
        pid = N_PEDIDOS + i
        cid = rnd.randint(1, N_CLIENTES)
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
        [9007, 9001, "2026-09-03", "concluido", "loja", 90.0],      # cliente_id inexistente (alto)
        [9008, 58, "2025-01-01", "concluido", "site", 120.0],       # data no passado distante
        [9009, 61, "2026-09-03", "pendente", "app", 410.0],         # status fora do dominio
        [9010, 70, "2026-09-03", "concluido", "telefone", 230.0],   # canal fora do dominio
        [9011, 85, "", "concluido", "site", 310.0],                 # data vazia
        [9012, 92, "2026-09-03", "concluido", "site", 9999999.0],   # valor absurdo (outlier)
    ]
    lote.extend(ruins)
    n4 = escrever(os.path.join(LOTE, "pedidos_novos.csv"),
                  ["pedido_id", "cliente_id", "data_pedido", "status", "canal", "valor"], lote)

    print("clientes.csv: %d linhas (300 clientes, 40 com versao antiga)" % n1)
    print("pedidos.csv:  %d linhas" % n2)
    print("itens.csv:    %d linhas" % n3)
    print("lote/pedidos_novos.csv: %d linhas (200 bons + 12 com defeito)" % n4)


if __name__ == "__main__":
    gerar()
