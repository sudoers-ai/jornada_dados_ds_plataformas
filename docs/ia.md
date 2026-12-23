# 🤖 A IA desta disciplina

> ⬅️ [README principal](../README.md)

Na etapa 5, a IA gera a descrição e a classificação de cada coluna da base. Aqui ela
funciona com uma **saída gravada e determinística**, e não com um modelo rodando ao vivo.

## Por quê

* **Cabe em 8 GB.** O Spark já ocupa boa parte da memória da máquina do aluno. Um modelo
  de linguagem local, rodando junto, estouraria o limite de uma máquina de 8 GB.
* **Mesma resposta em qualquer máquina.** A conferência é por números exatos. Uma IA ao
  vivo daria uma descrição um pouco diferente a cada execução, e a conferência não
  fecharia igual para todos. A saída gravada garante a mesma referência para todo mundo.
* **Sem nuvem e sem custo.** Nada é enviado para fora da máquina; não há serviço pago.

## Como é

A saída da IA fica gravada no repositório: para cada coluna, uma descrição e uma
classificação. Na etapa 5 você a junta com os tipos da tabela e escreve o `catalogo/dicionario.json`. O que você
exercita é o **fluxo**: a IA propõe, o dicionário fica junto da tabela, e — na etapa 6 —
a pessoa revisa o que a IA errou.

## O que fica para depois

Trocar a saída gravada por um modelo de linguagem local pequeno (quando couber junto do
Spark numa máquina de 8 GB) é uma oportunidade anotada para uma próxima versão. O fluxo da
disciplina não muda: só a origem das descrições.
