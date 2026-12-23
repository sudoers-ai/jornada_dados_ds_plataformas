# ✅ Checklist do aluno

> ⬅️ [README principal](../README.md)

Marque cada item só depois de ver a evidência. `make status` mostra onde você parou;
`make conferir e=N` confere a etapa N.

### 0) Ambiente

* [ ] **Windows:** segui o [guia do WSL2](./windows.md) e estou no terminal do Ubuntu
* [ ] `make verificar` terminou com **Tudo certo**
* [ ] `make subir` terminou com **Tudo no ar**
* [ ] http://localhost:9388 abre o JupyterLab na pasta `notebooks`

### 1) As camadas

* [ ] Rodei `01_as_camadas` inteiro, sem erro
* [ ] `make conferir e=1`: **Etapa 1 conferida** (bronze 540/5000/14976, silver 500/4553/13612)
* [ ] Preenchi a célula **Sua vez** do notebook

### 2) O primeiro job em Spark

* [ ] Vi a API e o Spark SQL darem o mesmo resultado
* [ ] `make conferir e=2`: **Etapa 2 conferida**

### 3) Preparar em escala

* [ ] A base tem uma linha por cliente (495 linhas)
* [ ] Fiz o "experimente errar" e vi a chave se repetir
* [ ] `make conferir e=3`: **Etapa 3 conferida**

### 4) Regras e dicionário

* [ ] Os 12 defeitos plantados foram barrados (200 aprovados, 12 reprovados)
* [ ] `make conferir e=4`: **Etapa 4 conferida**

### 5) A IA descreve e classifica

* [ ] O `catalogo/dicionario.json` tem as 11 colunas, com descrição e classificação
* [ ] `make conferir e=5`: **Etapa 5 conferida**

### 6) A pessoa revisa

* [ ] Corrigi o que a IA classificou errado e registrei quem revisou
* [ ] `make conferir e=6`: **Etapa 6 conferida**
* [ ] `make progresso` mostra **6 de 6**

### 7) Chamados do dia a dia

* [ ] `make cenarios` lista os nove chamados (Júnior, Pleno e Sênior)
* [ ] `make conferir c=j1` a `c=j3` (Júnior), `c=p1` a `c=p3` (Pleno) e `c=s1` a `c=s3` (Sênior): resolvidos

### Ao fim de cada aula

* [ ] Salvei os notebooks (`Ctrl + S`)
* [ ] `make derruba` (para o container e mantém o progresso)
