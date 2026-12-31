from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from accounts.permissions import IsStaff, IsSuperUser

from .models import Producto
from .serializers import ProductoSerializer


class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer

    def get_permissions(self):
        if self.action == "destroy":
            permission_classes = [IsSuperUser]
        else:
            permission_classes = [IsStaff | IsSuperUser]
        return [permission() for permission in permission_classes]

    @action(detail=True, methods=["post"])
    def desactivar(self, request, pk=None):
        producto = self.get_object()
        producto.activo = False
        producto.save()
        serializer = self.get_serializer(producto)
        return Response(serializer.data)
