from django.http import JsonResponse

from .models import Produto

def listar_produtos(request):
    produtos = Produto.objects.all().values('id', 'descricao', 'data', 'tipo', 'status', 'cliente', 'fornecedor')
    return JsonResponse(list(produtos), safe=False)