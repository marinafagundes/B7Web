from notificador import Notificador

class NotificadorEmail(Notificador):
    def enviar(self, mensagem):
        print(f" [E-MAIL] {mensagem}")
