from django.db import models

class Cliente(models.Model):
    PAGAMENTO_CHOICES = [
    ('PIX','Pix'),
    ('DEBITO','Debito'),
    ('CREDITO','Credito'),
    ('DINHEIRO','Dinheiro'),
    ('PENDENTE', 'Pendente')
    ]

    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    senha = models.CharField(max_length=128)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    pagamento = models.CharField(max_length=10, choices=PAGAMENTO_CHOICES, default='PENDENTE')


    def __str__(self):
        return f"{self.nome} ({self.pagamento})"