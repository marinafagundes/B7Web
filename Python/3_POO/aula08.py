# SRP - Single Responsability Principle

# A classe a seguir não respeita o SRP
# class RelatorioFinanceiro:
#     def calcular_dados(self, dados):
#         pass

#     def salvar_arquivo(self):
#         pass

#     def enviar_email(self, email):
#         pass

# A solução a seguir respeita o princípio SRP

class RelatorioFinanceiro:
    def calcular_dados(self, dados):
        # processar as informações
        pass

class RelatorioArquivo:
    def salvar_relatorio(self, relatorio: RelatorioFinanceiro):
        # salvar o arquivo I/O
        pass

class RelatorioEnvio:
    def enviar_email(self, relatorio: RelatorioFinanceiro):
        # enviar o e-mail
        pass

relatorio = RelatorioFinanceiro()
relatorio_arquivo = RelatorioArquivo()
relatorio_envio = RelatorioEnvio()

relatorio_pronto = relatorio.calcular_dados("abc")
relatorio_arquivo.salvar_relatorio(relatorio_pronto)
relatorio_envio.enviar_email(relatorio_pronto)

