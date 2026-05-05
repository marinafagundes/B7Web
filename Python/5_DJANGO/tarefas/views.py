from django.shortcuts import render, redirect, get_object_or_404
# "Resposta" da função em texto (mais simples)
from django.http import HttpResponse
from .forms import TarefaForm
from django.contrib.auth.decorators import login_required, permission_required
from .models import Tarefa
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.models import Group
# Create your views here.

# request: dados da requisição 
# ex.: usuário e senha, cookies, dados do cliente...
# A função faz o processamento que precisa e retorna frase como resposta
# Home é uma tela em branco só com uma frase
# Precisa ser associada a uma URL
@login_required # tela acessível só se o usuário estiver logado
def home(request):
    lista = Tarefa.objects.select_related('usuario', 'usuario__perfil').prefetch_related('etiquetas')
    # se tiver permissão pra ver todas, vê todas as tarefas
    # caso contrário, vê só as próprias tarefas
    if request.user.has_perm("tarefas.can_view_all_tarefas"):
        lista = lista.all()
    else:
        lista = lista.filter(usuario=request.user)
    # diminuir o número de consultas no banco (Join)
    # prefetch --> pegar quando é mais de uma informação (lista de etiquetas)
    for tarefa in lista:
        tarefa.etiquetas_lista = list(tarefa.etiquetas.all())
        # criar um item novo na lista e adicionar as etiquetas (mais simples)
        # alternativa: criar uma nova lista e adicionar as etiquetas manualmente

    return render(request, "tarefas/home.html", { 'tarefas': lista }) 

# tela só aparece se o usuário tiver as permissões 
@permission_required("tarefas.add_tarefa") # como é permissão nativa, não precisa do can_(...)
def add(request):
    if request.method == "POST":
        form = TarefaForm(request.POST)
        if form.is_valid(): 
            # nao sincroniza o formulário antes de adicionar o usuário
            tarefa = form.save(commit=False)
            tarefa.usuario = request.user
            tarefa.save()
            form.save_m2m()
            # N:N --> primeiro cria a tarefa e só depois as etiquetas
            return redirect("home") # Colocar o nome dado para a tela

    else:
        form = TarefaForm()
    
    return render(request, "tarefas/adicionar.html", { 'form': form }) 

def tarefa(request, id):
    tarefa = get_object_or_404(Tarefa, id=id)
    etiquetas = tarefa.etiquetas.all()
    return render(request, "tarefas/tarefa.html", { 'tarefa': tarefa }) 

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            # Criar o usuário
            user = form.save()
            # Colocar no grupo de usuários normais
            group = Group.objects.get(name="usuarios_normais")
            user.groups.add(group)
            # Logar o usuário
            login(request, user)
            # Redirecionar para tela de tarefas
            return redirect('home')

    else:
        form = UserCreationForm()

    return render(request, "registration/register.html", { 'form': form })
