from django.db import models
# Create your models here.


class Livros(models.Model):
   titulo = models.CharField(max_length=50, null=True)
   autor = models.CharField(max_length=50, null=True)
   preco = models.FloatField(max_length=50, null=True)
   editora = models.CharField(max_length=50, null=True)
   ano = models.FloatField(max_length=50, null=True)
   paginas = models.FloatField(max_length=50, null=True)
   isbn = models.IntegerField(max_length=50, null=True)
   categoria = models.CharField(max_length=50, null=True)
   idioma = models.CharField(max_length=50, null=True)
   descricao= models.CharField(max_length=50, null=True)
   cadastro= models.CharField(max_length=50, null=True)




class Cursos(models.Model):
   tempo = models.FloatField(max_length=50, null=True)
   coordenador = models.CharField(max_length=50, null=True)
   nomecurso = models.CharField(max_length=50, null=True)

from django.db import models

class Listagem(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    ano = models.PositiveIntegerField()
    
    def __str__(self):
        return f"{self.titulo} ({self.autor})"   