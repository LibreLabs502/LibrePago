from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .serializers import PlanSerializer
from .models import Plan

class PlanViewSet(viewsets.ModelViewSet):
    serializer_class = PlanSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Plan.objects.select_related("producto").all()
