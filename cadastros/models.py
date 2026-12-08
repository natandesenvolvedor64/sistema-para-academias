from django.db import models
from core.models import BaseModel

# Create your models here.

# "Modelo" do Aluno, é as colunas da tabelas, ou seja os dados que serão coletados e armazenados no banco de dados
class Aluno(BaseModel):
    nome = models.CharField(max_length=100)
    email = models.EmailField()
    telefone = models.CharField(max_length=20)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return self.nome

# "Modelo" do Instrutor, é as colunas da tabelas, ou seja os dados que serão coletados e armazenados no banco de dados
class Instrutor(BaseModel):
    nome = models.CharField(max_length=100)
    especialidade = models.CharField(max_length=100)
    email = models.EmailField()
    telefone = models.CharField(max_length=20)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return self.nome

# "Modelo" do Local, é as colunas da tabelas, ou seja os dados que serão coletados e armazenados no banco de dados
class Locais(BaseModel):
    nome = models.CharField(max_length=100) # Ex: Sala de Musculação, Estúdio Pilates
    endereco = models.TextField()
    capacidade_padrao = models.PositiveIntegerField()

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return self.nome
