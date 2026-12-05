import django_filters

from .models import Avaliacao, Paciente


class PacienteFilter(django_filters.FilterSet):
    nome = django_filters.CharFilter(lookup_expr='icontains', label='Nome contém')
    estagio_hy = django_filters.NumberFilter(label='Estágio (Hoehn e Yahr)')

    class Meta:
        model = Paciente
        fields = ['nome', 'estagio_hy']


class AvaliacaoFilter(django_filters.FilterSet):
    # filtro pelo id do paciente, para não listar pacientes de outros profissionais no formulário
    paciente = django_filters.NumberFilter(field_name='paciente', label='Paciente (id)')
    data_inicio = django_filters.DateFilter(field_name='data_avaliacao', lookup_expr='gte',
                                            label='Data início (AAAA-MM-DD)')
    data_fim = django_filters.DateFilter(field_name='data_avaliacao', lookup_expr='lte',
                                         label='Data fim (AAAA-MM-DD)')

    class Meta:
        model = Avaliacao
        fields = ['paciente', 'data_inicio', 'data_fim']
