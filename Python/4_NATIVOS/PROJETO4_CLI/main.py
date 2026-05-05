# python3 main.py --op soma/div/multi/sub --num1 15 --num2 2
# CLI de Calculadora

import argparse

parser = argparse.ArgumentParser(description="CLI de Calculadora")

parser.add_argument("--op", help="Operação a ser feita (soma, sub. multi, div)")
parser.add_argument("--num1", type=int, help="Número 1 da conta")
parser.add_argument("--num2", type=int, help="Número 2 da conta")

args = parser.parse_args()

result = 0

if args.op == "soma":
    result = args.num1 + args.num2
elif args.op == "sub":
    result = args.num1 - args.num2
elif args.op == "div":
    if args.num2 == 0:
        print("Não pode dividir por zero.")
        exit()
    else:
        result = args.num1 / args.num2
elif args.op == "multi":
    result = args.num1 * args.num2
else:
    print("Operação inválida!")
    exit()

print(f"Resultado = {result}")