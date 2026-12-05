from rest_framework.permissions import BasePermission

from .models import Avaliacao, Paciente


class IsDonoOuAdmin(BasePermission):
    """Admin acessa tudo; o profissional só acessa os próprios pacientes e avaliações."""

    message = 'Você só pode acessar os seus próprios pacientes e avaliações.'

    def has_object_permission(self, request, view, obj):
        if request.user.is_staff:
            return True
        if isinstance(obj, Paciente):
            return obj.profissional.usuario == request.user
        if isinstance(obj, Avaliacao):
            return obj.paciente.profissional.usuario == request.user
        return False
