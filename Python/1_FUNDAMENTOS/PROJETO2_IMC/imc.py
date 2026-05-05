def calculate_imc(height, weight):
    resultado = weight/(height * height)
    return resultado

height = float(input("Digite a sua altura (em m): "))
weight = float(input("Digite o seu peso (em kg): "))
imc = calculate_imc(height, weight)

print(f"Seu IMC é: {imc}")

if imc < 19.1:
    print("Você está abaixo do peso!")
elif imc <= 25.8:
    print("Você está no peso normal!")
elif imc <= 27.3:
    print("Você está um pouco acima do peso!")
elif imc <= 32.3:
    print("Você está acima do peso!")
else:
    print("Você está obeso(a)!")