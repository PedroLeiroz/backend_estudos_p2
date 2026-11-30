from rest_framework import serializers
from .models import Cliente

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = ['id', 'nome', 'email', 'senha', 'data_cadastro', 'pagamento']
        extra_kwargs = {'senha': {'write_only': True} , }