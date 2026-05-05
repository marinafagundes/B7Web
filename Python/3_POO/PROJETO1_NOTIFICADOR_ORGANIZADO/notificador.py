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