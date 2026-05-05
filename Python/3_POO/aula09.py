# OCP - Open/Closed Principle

# normalmente, quando há muito if/else, é interessante usar o OCP

# def calcular_frete(tipo, distancia):
#     if tipo == "sedex":
#         return distancia * 2.5
#     elif tipo == "comum":
#         return distancia * 1.5
#     elif tipo == "sedex10":
#         return distancia * 5
    
from abc import ABC, abstractmethod

class Frete(ABC):
    def calcular(self, distancia):
        pass

class FreteSedex(Frete):
    def calcular(self, distancia):
        return distancia * 2.5

class FreteComum(Frete):
    def calcular(self, distancia):
        return distancia * 1.5
    
class FreteSedex10(Frete):
    def calcular(self, distancia):
        return distancia * 5

# Implementação
def calcular_frete(tipo: Frete, distancia):
    return tipo.calcular(distancia)

print(calcular_frete(FreteComum(), 10))
print(calcular_frete(FreteSedex(), 10))
print(calcular_frete(FreteSedex10(), 10))