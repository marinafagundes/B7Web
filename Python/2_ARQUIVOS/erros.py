try: 
    # file = open("blablabla.txt", "r")
    number = int(input("Digite um número: "))
    print(f"Você digitou: {number}")
except FileNotFoundError: 
    print("O arquivo não foi encontrado...")
except ValueError:
    print("Você não digitou um número válido...")
except Exception: # ou else:
    print("Deu algum problema...")
finally:
    print("Terminou a execução...")