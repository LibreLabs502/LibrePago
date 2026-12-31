import pytest

from productos.models import Producto
from productos.serializers import ProductoSerializer


@pytest.mark.django_db
def test_serializer_crea_producto_valido():
    serializer = ProductoSerializer(
        data={
            "nombre": "LibreDrop",
            "descripcion": "Producto de prueba",
            "url_base": "https://drop.example.com",
        }
    )

    assert serializer.is_valid(), serializer.errors
    producto = serializer.save()

    assert producto.nombre == "LibreDrop"
    assert producto.codigo == "libredrop"
    assert producto.activo is True
    assert serializer.data["codigo"] == "libredrop"
    assert serializer.data["activo"] is True


@pytest.mark.django_db
def test_serializer_ignora_codigo_en_creacion():
    serializer = ProductoSerializer(
        data={
            "nombre": "LibreNexo",
            "codigo": "codigo-manual",
        }
    )

    assert serializer.is_valid(), serializer.errors
    producto = serializer.save()

    assert producto.codigo == "librenexo"


@pytest.mark.django_db
def test_serializer_ignora_codigo_en_edicion():
    producto = Producto.objects.create(nombre="LibreDrop")

    serializer = ProductoSerializer(
        producto,
        data={
            "nombre": "Libre Nexo",
            "codigo": "codigo-manual",
        },
        partial=True,
    )

    assert serializer.is_valid(), serializer.errors
    producto = serializer.save()

    assert producto.nombre == "Libre Nexo"
    assert producto.codigo == "libredrop"


@pytest.mark.django_db
def test_serializer_activo_es_de_solo_lectura():
    serializer = ProductoSerializer(
        data={
            "nombre": "LibreDrop",
            "activo": False,
        }
    )

    assert serializer.is_valid(), serializer.errors
    producto = serializer.save()
    assert producto.activo is True

    serializer = ProductoSerializer(
        producto,
        data={"activo": False},
        partial=True,
    )
    assert serializer.is_valid(), serializer.errors
    producto = serializer.save()
    assert producto.activo is True


def test_serializer_requiere_nombre():
    serializer = ProductoSerializer(data={})

    assert not serializer.is_valid()
    assert "nombre" in serializer.errors


@pytest.mark.django_db
def test_serializer_rechaza_nombre_duplicado():
    Producto.objects.create(nombre="LibreDrop")

    serializer = ProductoSerializer(data={"nombre": "LibreDrop"})

    assert not serializer.is_valid()
    assert "nombre" in serializer.errors


@pytest.mark.django_db
def test_serializer_rechaza_nombre_sin_slug_valido():
    serializer = ProductoSerializer(data={"nombre": "!!!"})

    assert not serializer.is_valid()
    assert "nombre" in serializer.errors


@pytest.mark.django_db
def test_serializer_rechaza_url_base_invalida():
    serializer = ProductoSerializer(
        data={
            "nombre": "LibreDrop",
            "url_base": "no-es-una-url",
        }
    )

    assert not serializer.is_valid()
    assert "url_base" in serializer.errors
