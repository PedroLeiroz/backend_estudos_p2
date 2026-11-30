from rest_framework.routers import SimpleRouter
from .views import FornecedorViewSet

router = SimpleRouter()
router.register('fornecedores', FornecedorViewSet)

urlpatterns = router.urls
