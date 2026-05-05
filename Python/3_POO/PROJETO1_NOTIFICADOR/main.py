# Criar um projeto de notificador que segue os princípios SOLID

from abc import ABC, abstractmethod

# SRP --> cada classe tem a sua própria responsabilidade;
# OCP --> padrão pré-fixado do OCP (fácil de adicionar, difícil de modificar);
# LSP --> qualquer notificador funciona;
# DIP --> injeção de dependência (lista) que espera a interface;
# ISP --> não há funções nulas;

class Notificador(ABC):
    @abstractmethod
    def enviar(self, mensagem):
        pass

class NotificadorEmail(Notificador):
    def enviar(self, mensagem):
        print(f" [E-MAIL] {mensagem}")

class NotificadorSMS(Notificador):
    def enviar(self, mensagem):
        print(f" [SMS] {mensagem}")
            
class NotificadorLog(Notificador):
    def enviar(self, mensagem):
        with open("log.txt", "a") as f:
            f.write(f"[LOG] {mensagem}\n")

class NotificadorWhatsApp(Notificador):
    def enviar(self, mensagem):
        print(f" [WhatsApp] {mensagem}")
    
# Gerenciador de notificações
# Lista que cadastra notificações e envia tudo de uma vez
class GerenciadorDeNotificacoes:
    def __init__(self, notificadores: list[Notificador]):
        self.notificadores = notificadores

    def enviar_todos(self, mensagem):
        for notificador in self.notificadores:
            notificador.enviar(mensagem)

# Uso real
email = NotificadorEmail()
sms = NotificadorSMS()
log = NotificadorLog()
zap = NotificadorWhatsApp()

gerenciador = GerenciadorDeNotificacoes([email, sms, log, zap])
gerenciador.enviar_todos("Mensagem enviada com sucesso!")