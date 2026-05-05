# ISP = Interface Segregation Principle

# from abc import ABC, abstractmethod

# class UsuarioBase(ABC):
#     @abstractmethod
#     def login(self):
#         pass

#     def logout(self):
#         pass

#     def alterar_senha(self):
#         pass

#     def cadastrar_usuario(self):
#         pass

# class Usuario(UsuarioBase):
#     # Implementar
#     def login(self):
#         pass

#     # Implementar
#     def logout(self):
#         pass

#     # Implementar
#     def alterar_senha(self):
#         pass

#     # Função nula
#     def cadastrar_usuario(self):
#         pass

# # Isso fere o princípio ISP
# # Porque é geral, mas um tipo de usuário implementa 3 funções
# # Mas outro tipo implementa 4
# # Não segue a mesma implementação
# # O correto seria segregar as classes para cada caso
# # Há críticas para esse princípio, pois muitos acham melhor ter uma classe única e geral
# class Admin(UsuarioBase):
#     # Implementar todas as 4 funções
#     def login(self):
#         pass

#     def logout(self):
#         pass

#     def alterar_senha(self):
#         pass

#     def cadastrar_usuario(self):
#         pass

from abc import ABC, abstractmethod

class UsuarioBase(ABC):
    @abstractmethod
    def login(self):
        pass

    def logout(self):
        pass

    def alterar_senha(self):
        pass

class AdminBase(UsuarioBase):
    def cadastrar_usuario(self):
        pass

class Usuario(UsuarioBase):
    # Implementar
    def login(self):
        pass

    # Implementar
    def logout(self):
        pass

    # Implementar
    def alterar_senha(self):
        pass

# Agora segue o princípio ISP
class Admin(AdminBase):
    # Implementar todas as 4 funções
    def login(self):
        pass

    def logout(self):
        pass

    def alterar_senha(self):
        pass

    def cadastrar_usuario(self):
        pass