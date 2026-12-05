from datetime import date

from rest_framework import serializers

from .models import Profissional, Paciente, Avaliacao


class ProfissionalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profissional
        fields = '__all__'


class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        fields = '__all__'
        extra_kwargs = {'profissional': {'required': False}}

    def get_fields(self):
        fields = super().get_fields()
        request = self.context.get('request')
        # só o admin pode escolher ou trocar o profissional responsável
        if request and not request.user.is_staff:
            fields['profissional'].read_only = True
        return fields

    def validate(self, attrs):
        # na edição parcial (PATCH) usa o valor já salvo quando o campo não vem
        nascimento = attrs.get('data_nascimento',
                               getattr(self.instance, 'data_nascimento', None))
        diagnostico = attrs.get('data_diagnostico',
                                getattr(self.instance, 'data_diagnostico', None))
        hoje = date.today()
        erros = {}
        if nascimento and nascimento > hoje:
            erros['data_nascimento'] = 'A data de nascimento não pode ser futura.'
        if diagnostico and diagnostico > hoje:
            erros['data_diagnostico'] = 'A data do diagnóstico não pode ser futura.'
        elif nascimento and diagnostico and diagnostico < nascimento:
            erros['data_diagnostico'] = ('A data do diagnóstico não pode ser '
                                         'anterior à data de nascimento.')
        if erros:
            raise serializers.ValidationError(erros)
        return attrs


class AvaliacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Avaliacao
        fields = '__all__'

    def get_fields(self):
        fields = super().get_fields()
        request = self.context.get('request')
        # o profissional só pode escolher entre os próprios pacientes
        if request and not request.user.is_staff:
            fields['paciente'].queryset = Paciente.objects.filter(
                profissional__usuario=request.user)
        return fields

    def validate_data_avaliacao(self, valor):
        if valor > date.today():
            raise serializers.ValidationError('A data não pode ser futura.')
        return valor

    def validate_paciente(self, paciente):
        user = self.context['request'].user
        if not user.is_staff and paciente.profissional.usuario != user:
            raise serializers.ValidationError('Este paciente não é seu.')
        return paciente

    def validate(self, attrs):
        paciente = attrs.get('paciente', getattr(self.instance, 'paciente', None))
        data = attrs.get('data_avaliacao',
                         getattr(self.instance, 'data_avaliacao', None))
        if paciente and data and data < paciente.data_nascimento:
            raise serializers.ValidationError({
                'data_avaliacao': 'A data da avaliação não pode ser anterior '
                                  'ao nascimento do paciente.'})
        return attrs