from django.db import models
from django.contrib.auth.models import User

class Etiqueta(models.Model):
    nome = models.CharField(unique=True)
    cor = models.CharField(default="#000000")

class Tarefa(models.Model):
    titulo = models.CharField(max_length=100)
    descricao = models.TextField(blank=True) # Opcional
    concluida = models.BooleanField(default=False) # Padrão: não concluída
    criada_em = models.DateTimeField(auto_now_add=True) # Data padrão é a atual
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    # CASCADE = se deletar o usuário, deleta as tarefas dele
    # PROTECT = usuário não pode ser deletado enquanto tiver tarefas    
    # SET_NULL = se o usuário for deletado, a tarefa vai ficar órfã --> chave estrangeira opcional
        # Boa opção para se já tiver registros
        # Outra opção (no erro) é definir um valor padrão 
        # que será aplicado para os registros já existentes
    # Deve colocar on_delete em chaves estrangeiras
    etiquetas = models.ManyToManyField(Etiqueta, blank=True) # N:N, opcional ter etiquetas

    # Permissões adicionais
    class Meta:
        permissions = [
            ("can_view_all_tarefas", "Can view tasks from all users")
        ]
    # Definir o texto padrão da tarefa (título)
    def __str__(self):
        return self.titulo
    
class Perfil(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE) # 1:1
    bio = models.TextField(blank=True)
    tema_escuro = models.BooleanField(default=False)

    def __str__(self):
        return f"Perfil de {self.usuario.username}"
    
