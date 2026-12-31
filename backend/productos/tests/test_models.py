import pytest
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction

from productos.models import Producto


@pytest.mark.django_db
def test_crear_producto_genera_codigo_y_valores_por_defecto():
    producto = Producto.objects.create(nombre="Libre Drop")

    assert producto.codigo == "libre-drop"
    assert producto.descripcion == ""
    assert producto.url_base == ""
    assert producto.activo is True
    assert producto.creado_en is not None
    assert producto.actualizado_en is not None


@pytest.mark.django_db
def test_codigo_permanece_estable_al_cambiar_nombre():
    producto = Producto.objects.create(nombre="LibreDrop")

    producto.nombre = "Libre Nexo"
    producto.save()
    producto.refresh_from_db()

    assert producto.nombre == "Libre Nexo"
    assert producto.codigo == "libredrop"


@pytest.mark.django_db
def test_colision_de_codigo_agrega_sufijo():
    primero = Producto.objects.create(nombre="Libre Drop")
    segundo = Producto.objects.create(nombre="libre-drop")
    tercero = Producto.objects.create(nombre="Libre  Drop")

    assert primero.codigo == "libre-drop"
    assert segundo.codigo == "libre-drop-2"
    assert tercero.codigo == "libre-drop-3"


@pytest.mark.django_db
def test_nombre_sin_caracteres_validos_para_slug_lanza_error():
    producto = Producto(nombre="!!!")

    with pytest.raises(ValidationError) as exc:
        producto.save()

    assert "nombre" in exc.value.message_dict


@pytest.mark.django_db
def test_nombre_es_unico():
    Producto.objects.create(nombre="LibreDrop")

    with pytest.raises(IntegrityError):
        with transaction.atomic():
            Producto.objects.create(nombre="LibreDrop")


def test_codigo_no_es_editable():
    campo = Producto._meta.get_field("codigo")

    assert campo.editable is False
    assert campo.unique is True


def test_str_devuelve_nombre():
    assert str(Producto(nombre="LibreDrop")) == "LibreDrop"
