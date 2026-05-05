class Conta:
    def __init__(self):
        self._saldo = 0

    def depositar(self, valor):
        self._saldo += float(valor)

    @property
    def saldo(self):
        return self._saldo

    def sacar(self, valor):
        if self._saldo >= float(valor):
            self._saldo -= valor
            return True
        else:
            return False



c1 = Conta()
c1.depositar(200)

qt = float(input("Quanto você deseja sacar? "))
if c1.sacar(qt) == True:
    print("Saque bem sucedido!")
else:
    print("Saldo insuficiente...")

print(c1.saldo)