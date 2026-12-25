from django.db import models
from django.utils.text import slugify
from apps.productos.models import Producto

class Plan(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name="planes")
    nombre = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    descripcion = models.TextField(blank=True)
    precio = models.IntegerField()
    moneda = models.CharField(max_length=3)
    intervalo_facturacion = models.CharField(max_length=20, blank=True)
    dias_prueba = models.IntegerField()
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["id", "-created_at"]
        verbose_name = "Plan"
        verbose_name_plural = "Planes"

    def __str__(self):
        return f"Plan de {self.producto}"

    def save(self, *args, **kwargs):
        base_slug = slugify(self.nombre)
        slug = base_slug
        contador = 1

        while Plan.objects.filter(slug=slug).exclude(pk=self.pk).exists():
            slug = f"{base_slug}-{contador}"
            contador =+ 1

        self.slug = slug

        super().save(*args, **kwargs)
