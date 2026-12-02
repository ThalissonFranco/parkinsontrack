from django.contrib import admin
from .models import Profissional, Paciente, Avaliacao

admin.site.register(Profissional)
admin.site.register(Paciente)
admin.site.register(Avaliacao)