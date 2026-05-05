# Criar CLI - processo em que passamos outros parâmetros na execução
# Duas formas de fazer isso

# Primeira forma
# import sys

# nome = sys.argv[1]
# print(sys.argv)
# print(f"Opa, {nome}!")

# Como rodar aqui:
# python3 main.py Bonieky 90

# Segunda forma
import argparse

# Inicia a biblioteca
parser = argparse.ArgumentParser(description="Script de teste")

# Cadastra parâmetros que serão recebidos
parser.add_argument("--nome", default="Ninguém", help="Nome do cidadão")
parser.add_argument("--idade", type=int, default=1, help="Idade do cidadão")

# Pegar os parâmetros
args = parser.parse_args()

print(f"Oi, {args.nome}, você tem {args.idade} anos")

# Como rodar aqui:
# python3 aula05.py --nome Bonieky --idade 90
# Teste:
# python3 aula05.py

# Ajuda
# python3 aula05.py --help
# python3 aula05.py -h