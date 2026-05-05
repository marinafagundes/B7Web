# LSP =  Liskov Substitution Principle

from abc import ABC, abstractmethod

class Exportador(ABC):
    @abstractmethod
    def exportar(self, dados):
        pass

class ExportadorCSV(Exportador):
    def exportar(self, dados):
        print("Exportando o CSV...")

class ExportadorPDF(Exportador):
    def exportar(self, dados):
        print("Exportando o PDF...")


# Implementação
def exportar_dados(exportador: Exportador, dados):
    exportador.exportar(dados)

# classe pai foi substituída por uma das filhas!
exportar_dados(ExportadorCSV(), "abc")
exportar_dados(ExportadorPDF(), "abc")