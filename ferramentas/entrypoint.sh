#!/bin/sh
# O container roda com o uid do aluno (para os arquivos salvos ficarem dele).
# Esse uid pode nao ter nome em /etc/passwd, e o Spark/Hadoop falha no login
# da JVM. Damos um nome a ele aqui, uma vez, na subida.
if ! getent passwd "$(id -u)" >/dev/null 2>&1; then
  echo "liga:x:$(id -u):$(id -g):liga:/tmp:/bin/bash" >> /etc/passwd 2>/dev/null || true
fi
exec "$@"
