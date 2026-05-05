class Modificador:
    @staticmethod
    def maiusculo(valor):
        return valor.upper()

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self._preco = float(preco)

    @property
    def preco(self):
        return self._preco
    
    @preco.setter
    def preco(self, novo_preco):
        if novo_preco > 0:
            self._preco = float(novo_preco)

nome_do_produto = Modificador.maiusculo(
    input("Qual o nome do produto? ")
    )

p1 = Produto(nome_do_produto, 100)
p1.preco = -50
print(f"{p1.nome} - R$ {p1.preco}")

p1.preco = 50
print(f"{p1.nome} - R$ {p1.preco}")