from rest_framework import serializers
from .models import Fornecedor

class FornecedorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Fornecedor
        fields = ['id', 'nome', 'email', 'senha', 'data_cadastro']
        extra_kwargs = {'senha': {'write_only': True},}