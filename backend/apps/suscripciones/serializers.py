from rest_framework import serializers
from .models import Suscripcion

class SuscripcionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Suscripcion
        fields = (
            "id",
            "cliente",
            "plan",
            "identificador_externo",
            "estado",
            "periodo_inicio",
            "periodo_fin",
            "prueba_finalizada_en",
            "gracia_finalizada_en",
            "cancelado_en",
            "created_at",
            "updated_at"
        )
        read_only_fields = (
            "id",
            "created_at",
            "updated_at"
        )
