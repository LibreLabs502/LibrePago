from rest_framework.routers import SimpleRouter

from .views import ProductoViewSet

router = SimpleRouter()
router.register("", ProductoViewSet, basename="producto")

urlpatterns = router.urls
