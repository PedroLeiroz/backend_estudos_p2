from rest_framework.routers import SimpleRouter
from .views import ProdutoViewSet

router = SimpleRouter()
router.register('produtos', ProdutoViewSet)

urlpatterns = router.urls
