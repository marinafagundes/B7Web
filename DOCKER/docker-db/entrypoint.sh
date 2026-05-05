#!/bin/sh

echo "Aguardando o banco de dados em db:5432"

while ! nc -z db 5432; do --> verifica se a porta está sendo utilizada
   sleep 1
done 

echo "Banco de dados disponível! Executando migrations..."
npx prisma migrate deploy/dev

echo "Iniciando a aplicação"
npm start