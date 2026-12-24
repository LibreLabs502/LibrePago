from django.db import models
from django.utils.text import slugify

class Productos(models.Model):
    nombre = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    activo = models.BooleanField(default=True)
    url_api = models.CharField(max_length=500)
    clave_api = models.CharField(max_length=512)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["id", "nombre"]
        verbose_name = "Producto"
        verbose_name_plural = "Productos"

    def __str__(self):
        return f"Producto {self.nombre}"

    def save(self, *args, **kwargs):
        base_slug = slugify(self.nombre)
        slug = base_slug
        contador = 1

        while Productos.objects.filter(slug=slug).exclude(pk=self.pk).exists():
            slug = f"{base_slug}-{contador}"
            contador =+ 1

        self.slug = slug

        super().save(*args, **kwargs)
