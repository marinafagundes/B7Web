from django.contrib import admin
from .models import Tarefa, Etiqueta, Perfil

# Tarefa
class TarefaAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'descricao', 'criada_em']

admin.site.register(Tarefa, TarefaAdmin)

# Etiqueta
class EtiquetaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'cor']

admin.site.register(Etiqueta, EtiquetaAdmin)

# Perfil
class PerfilAdmin(admin.ModelAdmin):
    list_display = ['bio', 'tema_escuro']

admin.site.register(Perfil, PerfilAdmin)
