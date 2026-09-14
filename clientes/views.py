from django.http import JsonResponse

from .models import Cliente

def listar_clientes(request):
    clientes = Cliente.objects.all().values('id','nome', 'email', 'data_cadastro', 'pagamento')
    return JsonResponse(list(clientes), safe=False)