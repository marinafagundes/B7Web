class Usuario:
    usuarios = []

    def __init__(self, nome):
        self.nome = nome
        Usuario.usuarios.append(self)

    def dar_oi(self):
        print(f"Oi, eu sou {self.nome}!")

    @classmethod
    def total_usuarios(cls):
        return len(cls.usuarios)

usuario1 = Usuario("Bonieky")
usuario1.dar_oi()

usuario2 = Usuario("Pedro")

usuario3 = Usuario("Ana")

print(Usuario.total_usuarios())