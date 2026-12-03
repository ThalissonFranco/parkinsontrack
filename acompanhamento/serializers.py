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


class AvaliacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Avaliacao
        fields = '__all__'

    def validate_data_avaliacao(self, valor):
        if valor > date.today():
            raise serializers.ValidationError('A data não pode ser futura.')
        return valor

    def validate_paciente(self, paciente):
        user = self.context['request'].user
        if not user.is_staff and paciente.profissional.usuario != user:
            raise serializers.ValidationError('Este paciente não é seu.')
        return paciente