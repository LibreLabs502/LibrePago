from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .serializers import SuscripcionSerializer
from .models import Suscripcion

class SuscripcionViewSet(viewsets.ModelViewSet):
    serializer_class = SuscripcionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Suscripcion.objects.select_related("cliente", "plan").all()
