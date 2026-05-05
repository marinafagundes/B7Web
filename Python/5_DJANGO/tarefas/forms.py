from django import forms 
from .models import Tarefa

class TarefaForm(forms.ModelForm):
    class Meta:
        model = Tarefa
        fields = ['titulo', 'descricao', 'etiquetas']
        # não coloca o usuário, porque deve ser o logado