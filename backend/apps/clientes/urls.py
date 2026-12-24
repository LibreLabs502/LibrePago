from rest_framework.routers import DefaultRouter
from django.urls import include, path
from .views import ClienteViewSet

router = DefaultRouter()

router.register("cliente", ClienteViewSet, basename="clientes")

urlpatterns = [
    path("", include(router.urls))
]
