from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Livros
from .models import Cursos
# Create your views here.
def home(request):
   return render(request, 'home.html')
   
def listagem(request):
    livros = Livros.objects.all()
    return render(request, 'livros.html', {'livros': livros})

def livros(request):
   if request.method=='GET':
       livros=Livros.objects.all()
       return render(request, 'livros.html',{'livros':livros})
   else:
       autor1=request.POST.get('autor')
       titulo1=request.POST.get('titulo')
       preco1=request.POST.get('preco')
       editora1=request.POST.get('editora')
       ano1=request.POST.get('ano')
       paginas1=request.POST.get('paginas')
       isbn1 =request.POST.get('isbn')
       categoria1 =request.POST.get('categoria')
       idioma1 =request.POST.get('idioma')
       descricao1=request.POST.get('descricao')
       cadastro1=request.POST.get('cadastro')

       livros=Livros(
           autor=autor1,
           preco=preco1,
           titulo=titulo1,
           editora=editora1,
           ano=ano1,
           paginas=paginas1,
           isbn=isbn1,
           categoria=categoria1,
           idioma=idioma1,
           descricao=descricao1,
           cadastro=cadastro1,
       )
       livros.save()
       return redirect('/confirmacao/')
    
def deletar(request, id):
   usuario=Usuario.objects.get(id=id)


   usuario.delete()


   return redirect('cadastro')


    
def deletarlivros(request, id):
   livros=Livros.objects.get(id=id)
   livros.delete()
   return redirect('livros')


def cursos(request):
   if request.method=='GET':
       cursos=Cursos.objects.all()
       return render(request, 'cursos.html', {'cursos':cursos})
   else:
       nomecurso1=request.POST.get('nomecurso')
       coordenador1=request.POST.get('coordenador')
       tempo1=request.POST.get('tempo')
       cursos=Cursos(
           tempo=tempo1,
           coordenador=coordenador1,
           nomecurso=nomecurso1, )
       cursos.save()
       return HttpResponse(f"Nome do curso:{nomecurso1}<br>Tempo:{tempo1}<br>Coordenador:{coordenador1}") 


def deletarcursos(request, id):
   cursos=Cursos.objects.get(id=id)
   cursos.delete()
   return redirect('cursos')
   
def contato(request):
   return render(request, 'contato.html')

def consultar(request):
   if request.method == 'GET':
      return render(request, 'consulta.html')
   else:
      titulo1=request.POST.get('titulo')
      titulo=Livros.objects.filter(titulo=titulo1)

      if titulo:
         return HttpResponse(f'Autor:{titulo.autor} Titulo:{titulo.titulo} <br> <a hef="/consultar/">Voltar</a>') 
      else:
         return HttpResponse(f'livro nao encontrado<br><a href="/consultar/">Voltar</a>')
      
def detalhes(request, id=None):
    if id:
        
        contexto = {'mensagem': f'ID recebido: {id}'}
    else:
        
        contexto = {'mensagem': 'Nenhum ID fornecido'}
    return render(request, 'detalhes.html', contexto)
    
    
def listagem(request, id=None):
    if id:
        
        contexto = {'mensagem': f'ID recebido: {id}'}
    else:
        contexto = {'mensagem': 'Nenhum ID fornecido'}
    return render(request, 'listagem.html', contexto)


def sistema(request, id=None):
    if id:
        
        contexto = {'mensagem': f'ID recebido: {id}'}
    else:
        
        contexto = {'mensagem': 'Nenhum ID fornecido'}
    return render(request, 'sistema.html', contexto)


def confirmacao(request):
    return render(request, 'confirmacao.html')