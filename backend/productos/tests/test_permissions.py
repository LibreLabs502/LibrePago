import pytest
from django.urls import reverse
from rest_framework.test import APIClient

from accounts.models import User
from productos.models import Producto


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def producto(db):
    return Producto.objects.create(nombre="LibreDrop")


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
def normal_user(db):
    return User.objects.create_user(
        username="normal",
        full_name="Normal",
        email="normal@example.com",
        password="ClaveSegura123!",
    )


@pytest.fixture
def superuser(db):
    return User.objects.create_superuser(
        username="root",
        full_name="Root",
        email="root@example.com",
        password="ClaveSegura123!",
    )


def payload(nombre="LibreNexo"):
    return {"nombre": nombre, "descripcion": "Descripción"}


@pytest.mark.django_db
def test_anonimo_recibe_401(api_client, producto):
    assert api_client.get(reverse("producto-list")).status_code == 401
    assert (
        api_client.get(reverse("producto-detail", args=[producto.pk])).status_code
        == 401
    )


@pytest.mark.django_db
def test_usuario_sin_staff_recibe_403(api_client, producto, normal_user):
    api_client.force_authenticate(user=normal_user)

    assert api_client.get(reverse("producto-list")).status_code == 403
    assert (
        api_client.get(reverse("producto-detail", args=[producto.pk])).status_code
        == 403
    )
    assert api_client.post(reverse("producto-list"), payload(), format="json").status_code == 403
    assert (
        api_client.patch(
            reverse("producto-detail", args=[producto.pk]),
            {"descripcion": "Cambio"},
            format="json",
        ).status_code
        == 403
    )
    assert (
        api_client.post(
            reverse("producto-desactivar", args=[producto.pk])
        ).status_code
        == 403
    )
    assert (
        api_client.delete(
            reverse("producto-detail", args=[producto.pk])
        ).status_code
        == 403
    )


@pytest.mark.django_db
def test_staff_puede_listar_consultar_crear_editar_y_desactivar(
    api_client, producto, staff_user
):
    api_client.force_authenticate(user=staff_user)

    assert api_client.get(reverse("producto-list")).status_code == 200
    assert (
        api_client.get(reverse("producto-detail", args=[producto.pk])).status_code
        == 200
    )
    assert api_client.post(reverse("producto-list"), payload(), format="json").status_code == 201
    assert (
        api_client.patch(
            reverse("producto-detail", args=[producto.pk]),
            {"descripcion": "Actualizada"},
            format="json",
        ).status_code
        == 200
    )
    assert (
        api_client.post(
            reverse("producto-desactivar", args=[producto.pk])
        ).status_code
        == 200
    )


@pytest.mark.django_db
def test_staff_no_puede_eliminar_producto(api_client, producto, staff_user):
    api_client.force_authenticate(user=staff_user)

    response = api_client.delete(reverse("producto-detail", args=[producto.pk]))

    assert response.status_code == 403
    assert Producto.objects.filter(pk=producto.pk).exists()


@pytest.mark.django_db
def test_superuser_puede_eliminar_producto(api_client, producto, superuser):
    api_client.force_authenticate(user=superuser)

    response = api_client.delete(reverse("producto-detail", args=[producto.pk]))

    assert response.status_code == 204
    assert not Producto.objects.filter(pk=producto.pk).exists()


@pytest.mark.django_db
def test_superuser_sin_is_staff_puede_operar(api_client, producto):
    superuser = User.objects.create_user(
        username="super_sin_staff",
        full_name="Super Sin Staff",
        email="super@example.com",
        password="ClaveSegura123!",
        is_staff=False,
        is_superuser=True,
    )
    api_client.force_authenticate(user=superuser)

    assert api_client.get(reverse("producto-list")).status_code == 200
    assert api_client.post(reverse("producto-list"), payload(), format="json").status_code == 201
    assert (
        api_client.delete(
            reverse("producto-detail", args=[producto.pk])
        ).status_code
        == 204
    )
