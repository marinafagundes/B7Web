# Herança: todo cachorro é um animal --> Acoplado

# class Animal: 
#     def fazer_som(self):
#         print("Algum som")

# class Cachorro(Animal):
#     pass
# dog = Cachorro()
# dog.fazer_som()

# Composição: todo carro TEM um motor --> Desacoplado

class Motor:
    def ligar(self):
        print("Ligando...")

class Carro:
    def __init__(self):
        self.motor = Motor

    def ligar(self):
        self.motor.ligar(self)

fiat = Carro()
fiat.ligar()