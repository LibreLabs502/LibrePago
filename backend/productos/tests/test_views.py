import pytest
from django.urls import reverse
from rest_framework.test import APIClient

from accounts.models import User
from productos.models import Producto


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def staff_user(db):
    return User.objects.create_user(
        username="staff",
        full_name="Staff",
        email="staff@example.com",
        password="ClaveSegura123!",
        is_staff=True,
    )


@pytest.fixture
def authenticated_client(api_client, staff_user):
    api_client.force_authenticate(user=staff_user)
    return api_client


@pytest.fixture
def superuser_client(api_client, db):
    superuser = User.objects.create_superuser(
        username="root",
        full_name="Root",
        email="root@example.com",
        password="ClaveSegura123!",
    )
    api_client.force_authenticate(user=superuser)
    return api_client


@pytest.mark.django_db
def test_urls_bajo_prefijo_productos():
    assert reverse("producto-list") == "/productos/"


@pytest.mark.django_db
def test_listar_productos(authenticated_client):
    Producto.objects.create(nombre="LibreNexo")
    Producto.objects.create(nombre="LibreDrop")

    response = authenticated_client.get(reverse("producto-list"))

    assert response.status_code == 200
    assert [item["nombre"] for item in response.data] == [
        "LibreDrop",
        "LibreNexo",
    ]


@pytest.mark.django_db
def test_consultar_producto(authenticated_client):
    producto = Producto.objects.create(nombre="LibreDrop")

    response = authenticated_client.get(
        reverse("producto-detail", args=[producto.pk])
    )

    assert response.status_code == 200
    assert response.data["nombre"] == "LibreDrop"
    assert response.data["codigo"] == "libredrop"
    assert response.data["activo"] is True


@pytest.mark.django_db
def test_crear_producto(authenticated_client):
    response = authenticated_client.post(
        reverse("producto-list"),
        {
            "nombre": "Libre Drop",
            "descripcion": "Producto de prueba",
            "url_base": "https://drop.example.com",
            "codigo": "manual",
            "activo": False,
        },
        format="json",
    )

    assert response.status_code == 201
    assert response.data["codigo"] == "libre-drop"
    assert response.data["activo"] is True
    assert response.data["descripcion"] == "Producto de prueba"
    producto = Producto.objects.get(nombre="Libre Drop")
    assert producto.codigo == "libre-drop"


@pytest.mark.django_db
def test_crear_producto_con_datos_invalidos(authenticated_client):
    response = authenticated_client.post(
        reverse("producto-list"),
        {"nombre": "!!!"},
        format="json",
    )

    assert response.status_code == 400
    assert "nombre" in response.data


@pytest.mark.django_db
def test_editar_producto_put_mantiene_codigo(authenticated_client):
    producto = Producto.objects.create(nombre="LibreDrop")

    response = authenticated_client.put(
        reverse("producto-detail", args=[producto.pk]),
        {
            "nombre": "Libre Nexo",
            "descripcion": "Nueva descripción",
            "url_base": "https://nexo.example.com",
        },
        format="json",
    )

    assert response.status_code == 200
    producto.refresh_from_db()
    assert producto.nombre == "Libre Nexo"
    assert producto.codigo == "libredrop"
    assert producto.descripcion == "Nueva descripción"


@pytest.mark.django_db
def test_editar_producto_patch(authenticated_client):
    producto = Producto.objects.create(nombre="LibreDrop")

    response = authenticated_client.patch(
        reverse("producto-detail", args=[producto.pk]),
        {"descripcion": "Solo descripción"},
        format="json",
    )

    assert response.status_code == 200
    producto.refresh_from_db()
    assert producto.nombre == "LibreDrop"
    assert producto.descripcion == "Solo descripción"


@pytest.mark.django_db
def test_desactivar_producto(authenticated_client):
    producto = Producto.objects.create(nombre="LibreDrop")

    response = authenticated_client.post(
        reverse("producto-desactivar", args=[producto.pk])
    )

    assert response.status_code == 200
    assert response.data["activo"] is False
    producto.refresh_from_db()
    assert producto.activo is False


@pytest.mark.django_db
def test_desactivar_producto_es_idempotente(authenticated_client):
    producto = Producto.objects.create(nombre="LibreDrop", activo=False)

    response = authenticated_client.post(
        reverse("producto-desactivar", args=[producto.pk])
    )

    assert response.status_code == 200
    assert response.data["activo"] is False


@pytest.mark.django_db
def test_eliminar_producto_con_superusuario(superuser_client):
    producto = Producto.objects.create(nombre="LibreDrop")

    response = superuser_client.delete(
        reverse("producto-detail", args=[producto.pk])
    )

    assert response.status_code == 204
    assert not Producto.objects.filter(pk=producto.pk).exists()
