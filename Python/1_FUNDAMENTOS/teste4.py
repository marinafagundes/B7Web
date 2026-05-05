# class Product:
#     def resumir(self):
#         print(f"{self.name} custa R$ {self.price}")

# p1 = Product()
# p1.name = "CD de Linkin Park"
# p1.price = 20

# p2 = Product()
# p2.name = "DVD de System of a Down"
# p2.price = 40

# p1.resumir()
# p2.resumir()

 #----------

# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price

#     def resumir(self):
#         print(f"{self.name} custa R$ {self.price}")

# p1 = Product("CD de Linkin Park", 20)

# p2 = Product("DVD de System of a Down", 40)

# p1.resumir()
# p2.resumir()

# --------

class Product:
    def __init__(self, name, price):
        self._name = name
        self._price = price

    def get_name(self):
        return(self._name)
    
    def get_price(self):
        return(self._price)

    def set_name(self, new_name):
        self._name = new_name
    
    def set_price(self, new_price):
        self._price = float(new_price)

    def resumir(self):
        print(f"{self._name} custa R$ {self._price}")

p1 = Product("CD de Linkin Park", 20)

p2 = Product("DVD de System of a Down", 40)

p1.resumir()
p2.resumir()

p1.set_name("CD de Balão Mágico")
p1.set_price(15)

print(p1.get_name())
print(p1.get_price())
p1.resumir()