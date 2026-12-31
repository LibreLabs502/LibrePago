from django.utils.text import slugify
from rest_framework import serializers

from .models import Producto


class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = (
            "id",
            "nombre",
            "codigo",
            "descripcion",
            "url_base",
            "activo",
            "creado_en",
            "actualizado_en",
        )
        read_only_fields = (
            "id",
            "codigo",
            "activo",
            "creado_en",
            "actualizado_en",
        )

    def validate_nombre(self, value):
        if not slugify(value):
            raise serializers.ValidationError(
                "El nombre debe contener al menos un carácter válido para generar el código."
            )
        return value
