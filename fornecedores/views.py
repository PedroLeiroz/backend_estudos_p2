from django.http import JsonResponse

from .models import Fornecedor

def listar_fornecedores(request):
    fornecedores = Fornecedor.objects.all().values('id','nome', 'email', 'data_cadastro')
    return JsonResponse(list(fornecedores), safe=False)