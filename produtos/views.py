from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Produto
from .serializers import ProdutoSerializer


class ProdutoViewSet(viewsets.ModelViewSet):
    queryset = Produto.objects.all()
    serializer_class = ProdutoSerializer

    @action(detail=False, methods=['get'])
    def pendentes(self, request):
        produtos = Produto.objects.filter(status='PENDENTE')
        serializer = self.get_serializer(produtos, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def pagas(self, request):
        produtos = Produto.objects.filter(status='PAGO')
        serializer = self.get_serializer(produtos, many=True)
        return Response(serializer.data)