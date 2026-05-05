class Pagamento:
    def pagar(self, valor):
        print(f"Pagando R$ {valor}")

class PagamentoPromessa(Pagamento):
    pass

class PagamentoCartao(Pagamento):
    # sobrescreveu a função pagar
    # polimorfismo
    def pagar(self, valor):
        print(f"Pagando no cartão R$ {valor}")

class PagamentoPix(Pagamento):
    def pagar(self, valor):
        print(f"Pagando no pix R$ {valor}")

# meio: Pagamento --> tipagem (o tipo é o pai)
def realizar_pagamento(meio: Pagamento, valor):
    meio.pagar(valor)

promessa = PagamentoPromessa()
cartao = PagamentoCartao()
pix = PagamentoPix()

realizar_pagamento(cartao,150)
realizar_pagamento(pix,150)
realizar_pagamento(promessa,150)