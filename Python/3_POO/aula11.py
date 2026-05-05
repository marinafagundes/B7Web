# DIP = Dependency Inversion Principle
# Injeção de dependência

# class EnviadorEmail:
#     def enviar(self, email):
#         print("E-mail enviado com sucesso!")

# class EnviadorSMS:
#     def enviar(self, email):
#         print("SMS enviado com sucesso!")

# class CadastroUsuario:
#     def __init__(self, enviador):
#         self.enviador = enviador
#     def cadastrar(self, nome, email):
#         # processo para salvar o usuário
#         self.enviador.enviar(email)

# # Implementação
# # Não segue o DIP, pois CadastroUsuario (geral) depende de uma classe específica (EnviadorEmail)
# # Já depende de ser enviador e-mail
# # O correto seria depender de uma interface!
# enviador_email = EnviadorEmail()
# cadastro = CadastroUsuario(enviador_email)

# cadastro.cadastrar("Bonieky", "suporte@b7web.com.br")

from abc import ABC, abstractmethod

class Enviador(ABC):
    @abstractmethod
    def enviar(self, email):
        pass

class EnviadorEmail(Enviador):
    def enviar(self, email):
        print("E-mail enviado com sucesso!")

class EnviadorSMS(Enviador):
    def enviar(self, email):
        print("SMS enviado com sucesso!")

class CadastroUsuario:
    def __init__(self, enviador: Enviador):
        self.enviador = enviador
    def cadastrar(self, nome, email):
        # processo para salvar o usuário
        self.enviador.enviar(email)

# Implementação
# Segue o DIP, pois CadastroUsuario (geral) depende de uma interface (Enviador)
enviador_email = EnviadorEmail()
enviador_sms = EnviadorSMS()
cadastro = CadastroUsuario(enviador_email)

cadastro.cadastrar("Bonieky", "suporte@b7web.com.br")

cadastro = CadastroUsuario(enviador_sms)
cadastro.cadastrar("Bonieky", "XX XXXXX-XXXX")