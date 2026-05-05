import random

# Gera número aleatório entre 0 e 1
numero = random.random()

print(numero)

# Gera número inteiro aleatório na faixa que você informar
numero2 = random.randint(1, 100)
print(numero2)

# Gera número decimal aleatório na faixa que você informar
numero3 = random.uniform(1.5, 2.5)
print(numero3)

# Por exemplo, quer gerar senha de 4 dígitos
# Pode gerar cada número aleatoriamente, caso queira misturar com letras
numero4 = random.randint(1111, 9999)
print(numero4)

# Sortear nomes da lista
nomes = ["Bonieky", "Pedro", "João", "Rafael", "Larissa", "Joana"]
# Sortear apenas um item
print(random.choice(nomes))
# Sortear mais de um item
# Pode vir itens repetidos
print(random.choices(nomes, weights=[1, 1, 1, 1, 1, 1], k=2))
print(random.choices(nomes, k=3))

# Para evitar a repetição de choices
# "Exclui" o item repetido da lista
print(random.sample(nomes, k=2))

# Outro exemplo
vogais = [ "a", "e", "i", "o", "u"]
print(random.choice(vogais))