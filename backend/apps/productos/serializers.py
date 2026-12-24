from rest_framework import serializers
from .models import Productos

class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Productos
        fields = [
            "id",
            "nombre",
            "slug",
            "activo",
            "url_api",
            "clave_api",
            "created_at",
            "updated_at"
        ]
        read_only_fields = ["id", "created_at", "updated_at", "slug"]
