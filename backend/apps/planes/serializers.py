from rest_framework import serializers
from .models import Plan

class PlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plan
        fields = (
            "id",
            "producto",
            "nombre",
            "slug",
            "descripcion",
            "precio",
            "moneda",
            "intervalo_facturacion",
            "dias_prueba",
            "activo",
            "created_at",
            "updated_at"
        )
        read_only_fields = (
            "id",
            "slug",
            "created_at",
            "updated_at"
        )
