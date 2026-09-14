from django.urls import path

from .views import listar_fornecedores


urlpatterns =[
    path('fornecedores/', listar_fornecedores),
]