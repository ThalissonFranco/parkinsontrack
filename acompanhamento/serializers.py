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