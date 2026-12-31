from django.core.exceptions import ValidationError
from django.db import models
from django.utils.text import slugify


class Producto(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    codigo = models.SlugField(max_length=100, unique=True, editable=False)
    descripcion = models.TextField(blank=True, default="")
    url_base = models.URLField(blank=True, default="")
    activo = models.BooleanField(default=True)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("nombre",)
        verbose_name = "producto"
        verbose_name_plural = "productos"

    def __str__(self):
        return self.nombre

    def _generar_codigo(self):
        max_length = self._meta.get_field("codigo").max_length
        base = slugify(self.nombre)[:max_length]
        if not base:
            raise ValidationError(
                {
                    "nombre": (
                        "El nombre debe contener al menos un carácter válido "
                        "para generar el código."
                    )
                }
            )

        codigo = base
        contador = 2
        productos = Producto.objects.all()
        if self.pk:
            productos = productos.exclude(pk=self.pk)

        while productos.filter(codigo=codigo).exists():
            sufijo = f"-{contador}"
            codigo = f"{base[:max_length - len(sufijo)]}{sufijo}"
            contador += 1

        return codigo

    def save(self, *args, **kwargs):
        if not self.codigo:
            self.codigo = self._generar_codigo()
        super().save(*args, **kwargs)
