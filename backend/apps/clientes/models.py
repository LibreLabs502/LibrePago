from django.db import models

from apps.productos.models import Producto

class Cliente(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name="clientes")
    identificador_externo = models.CharField(max_length=255)
    nombre = models.CharField(max_length=255)
    correo = models.EmailField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["id", "-created_at"]
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"

    def __str__(self):
        return f"Cliente {self.nombre}"
