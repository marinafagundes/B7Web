from notificador import Notificador

# Gerenciador de notificações
# Lista que cadastra notificações e envia tudo de uma vez
class GerenciadorDeNotificacoes:
    def __init__(self, notificadores: list[Notificador]):
        self.notificadores = notificadores

    def enviar_todos(self, mensagem):
        for notificador in self.notificadores:
            notificador.enviar(mensagem)
