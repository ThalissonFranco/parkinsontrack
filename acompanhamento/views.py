from django.db.models import Avg, Count, Max, Min
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response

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

    @action(detail=True, methods=['get'], filterset_class=None)
    def avaliacoes(self, request, pk=None):
        """Histórico de avaliações do paciente, da mais antiga para a mais recente."""
        paciente = self.get_object()
        avaliacoes = paciente.avaliacoes.order_by('data_avaliacao', 'id')
        serializer = AvaliacaoSerializer(avaliacoes, many=True,
                                         context={'request': request})
        return Response(serializer.data)

    @action(detail=True, methods=['get'], filterset_class=None)
    def resumo(self, request, pk=None):
        """Média dos indicadores motores do paciente."""
        paciente = self.get_object()
        dados = paciente.avaliacoes.aggregate(
            total_avaliacoes=Count('id'),
            primeira_avaliacao=Min('data_avaliacao'),
            ultima_avaliacao=Max('data_avaliacao'),
            tremor=Avg('tremor'),
            rigidez=Avg('rigidez'),
            bradicinesia=Avg('bradicinesia'),
            equilibrio=Avg('equilibrio'),
        )
        indicadores = ['tremor', 'rigidez', 'bradicinesia', 'equilibrio']
        medias = {campo: round(dados[campo], 2) if dados[campo] is not None else None
                  for campo in indicadores}
        return Response({
            'paciente': paciente.id,
            'nome': paciente.nome,
            'total_avaliacoes': dados['total_avaliacoes'],
            'primeira_avaliacao': dados['primeira_avaliacao'],
            'ultima_avaliacao': dados['ultima_avaliacao'],
            'medias': medias,
        })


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