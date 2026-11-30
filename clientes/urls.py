from django.urls import path
from .views import clientes_lista, cliente_detalhe, listar_clientes_despesas



urlpatterns = [
    path('clientes/', clientes_lista),
    path('clientes/despesas/', listar_clientes_despesas),
    path('clientes/<int:id>/', cliente_detalhe)
]