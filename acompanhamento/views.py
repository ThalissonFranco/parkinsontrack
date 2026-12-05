from rest_framework import viewsets
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.permissions import IsAdminUser, IsAuthenticated

from .filters import AvaliacaoFilter, PacienteFilter
from .models import Profissional, Paciente, Avaliacao
from .permissions import IsDonoOuAdmin
from .serializers import (ProfissionalSerializer, PacienteSerializer,
                          AvaliacaoSerializer)


class ProfissionalViewSet(viewsets.ModelViewSet):
    queryset = Profissional.objects.all().order_by('nome')
    serializer_class = ProfissionalSerializer
    permission_classes = [IsAdminUser]


class PacienteViewSet(viewsets.ModelViewSet):
    serializer_class = PacienteSerializer
    permission_classes = [IsAuthenticated, IsDonoOuAdmin]
    filterset_class = PacienteFilter

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            qs = Paciente.objects.all()
        else:
            qs = Paciente.objects.filter(profissional__usuario=user)
        return qs.order_by('nome')

    def perform_create(self, serializer):
        user = self.request.user
        if user.is_staff:
            if 'profissional' not in serializer.validated_data:
                raise ValidationError(
                    {'profissional': 'Obrigatório para administrador.'})
            serializer.save()
        else:
            profissional = getattr(user, 'profissional', None)
            if profissional is None:
                raise PermissionDenied('Usuário sem perfil de profissional.')
            serializer.save(profissional=profissional)


class AvaliacaoViewSet(viewsets.ModelViewSet):
    serializer_class = AvaliacaoSerializer
    permission_classes = [IsAuthenticated, IsDonoOuAdmin]
    filterset_class = AvaliacaoFilter

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            qs = Avaliacao.objects.all()
        else:
            qs = Avaliacao.objects.filter(paciente__profissional__usuario=user)
        return qs.order_by('-data_avaliacao')