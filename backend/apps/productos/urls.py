from rest_framework.routers import DefaultRouter
from .views import ProductosViewSet
from django.urls import path, include

router = DefaultRouter()

router.register("producto", ProductosViewSet, basename="productos")

urlpatterns = [
    path("", include(router.urls))
]
