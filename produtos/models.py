from django.db import models
from clientes.models import Cliente
from fornecedores.models import Fornecedor


class Produto(models.Model):
    TIPO_CHOICES = [
    ('LIMPEZA','Limpeza'),
    ('AUTOMOTIVO','Automotivo'),
    ('ESCOLAR','Escolar'),
    ('ELETRONICO','Eletronico'),
    ]

    STATUS_CHOICES = [
    ('VENDIDO','Vendido'),
    ('ESTOQUE','Estoque'),
    ('EM_TRANSITO','Em_transito'),
]
    descricao = models.CharField(max_length=200)
    valor = models.DecimalField(max_digits=15, decimal_places=2)
    data = models.DateField()
    tipo = models.CharField(max_length=15,choices=TIPO_CHOICES)
    status = models.CharField(max_length=15,choices=STATUS_CHOICES, default='PENDENTE')
    cliente = models.ForeignKey(Cliente,on_delete=models.CASCADE)
    fornecedor = models.ForeignKey(Fornecedor,on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.descricao} - {self.valor}"