from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Productos
from .serializers import ProductoSerializer

class ProductosViewSet(viewsets.ModelViewSet):
    serializer_class = ProductoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Productos.objects.all()
