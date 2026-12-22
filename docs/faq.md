# ❓ FAQ

> ⬅️ [README principal](../README.md)

**O `make subir` demora.** Na primeira vez, o Docker baixa a imagem e instala o Spark e o
Java — pode levar alguns minutos. Depois é rápido.

**`ModuleNotFoundError: No module named 'pyspark'`.** O notebook foi aberto fora do
container. Abra pelo JupyterLab em http://localhost:9388, na pasta `notebooks`.

**O Spark demora a iniciar na primeira célula.** Ele sobe uma JVM; a primeira ação leva
alguns segundos. As seguintes são rápidas.

**`make conferir e=3` dá ❌ de contagem.** Reveja os filtros e as junções: uma linha a mais
ou a menos muda a conta. O texto do ❌ diz a tabela e o número esperado.

**`a chave ... se repete`.** Uma junção multiplicou linhas. Agregue (some, conte) ANTES de
juntar, não depois.

**Quero recomeçar uma etapa.** `make refazer e=N` apaga as tabelas daquela etapa. Para
recomeçar os dados do zero: `make carregar args=--limpar`.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

**A porta 9388 está ocupada.** Abra o `.env`, troque `PORTA_JUPYTER` e rode `make subir`.

**Perco o meu trabalho com `make derruba`?** Não. Os notebooks, o lago (`dados/`) e o
catálogo ficam na pasta. `make derruba` só para o container.

**A memória estourou.** Feche programas pesados. O Spark está configurado enxuto
(`driver.memory=1g`, `local[1]`) para caber em 8 GB.

Ainda com problema? `make diagnostico`, copie a saída e mande ao instrutor.
