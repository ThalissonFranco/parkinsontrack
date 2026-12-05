from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

NOTA = [MaxValueValidator(4)]
ESTAGIO = [MinValueValidator(1), MaxValueValidator(5)]


class Profissional(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    nome = models.CharField(max_length=120)
    especialidade = models.CharField(max_length=80)
    registro_profissional = models.CharField(max_length=30)

    def __str__(self):
        return self.nome


class Paciente(models.Model):
    SEXO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Feminino'),
        ('O', 'Outro'),
    ]

    profissional = models.ForeignKey(Profissional, on_delete=models.PROTECT,
                                     related_name='pacientes')
    nome = models.CharField(max_length=120)
    data_nascimento = models.DateField()
    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES)
    data_diagnostico = models.DateField()
    estagio_hy = models.PositiveSmallIntegerField(validators=ESTAGIO)
    observacoes = models.TextField(blank=True)

    def __str__(self):
        return self.nome


class Avaliacao(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE,
                                 related_name='avaliacoes')
    data_avaliacao = models.DateField()
    tremor = models.PositiveSmallIntegerField(validators=NOTA)
    rigidez = models.PositiveSmallIntegerField(validators=NOTA)
    bradicinesia = models.PositiveSmallIntegerField(validators=NOTA)
    equilibrio = models.PositiveSmallIntegerField(validators=NOTA)
    em_uso_medicacao = models.BooleanField(default=False)
    observacoes = models.TextField(blank=True)

    def __str__(self):
        return f'{self.paciente} - {self.data_avaliacao}'