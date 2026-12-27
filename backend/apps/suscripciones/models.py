from django.db import models
from apps.clientes.models import Cliente
from apps.planes.models import Plan

class Suscripcion(models.Model):
    class Estados(models.TextChoices):
        PRUEBA = "prueba"
        ACTIVA = "activa"
        VENCIDA = "vencida"
        SUSPENDIDA = "suspendida"
        CANCELADA = "cancelada"

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name="suscripciones")
    plan = models.ForeignKey(Plan, on_delete=models.CASCADE, related_name="suscripciones")
    identificador_externo = models.CharField(max_length=255)
    estado = models.CharField(max_length=30, choices=Estados, default=Estados.ACTIVA)
    periodo_inicio = models.DateField()
    periodo_fin = models.DateField()
    prueba_finaliza_en = models.DateField(blank=True, null=True)
    gracia_finaliza_en = models.DateField()
    cancelado_en = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["id", "cliente", "-created_at"]
        verbose_name = "Suscripcion"
        verbose_name_plural = "Suscripciones"

    def __str__(self):
        return f"Suscripcion de {self.cliente}"
