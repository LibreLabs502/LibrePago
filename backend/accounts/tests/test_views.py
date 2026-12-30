import pytest
from django.urls import reverse
from rest_framework.test import APIClient

from accounts.models import User


def registration_payload(**overrides):
    data = {
        "username": "nuevo_admin",
        "full_name": "Nuevo Admin",
        "email": "nuevo@example.com",
        "password": "ClaveSegura123!",
        "confirm_password": "ClaveSegura123!",
    }
    data.update(overrides)
    return data


@pytest.fixture
def api_client():
    return APIClient()


@pytest.mark.django_db
def test_anonymous_cannot_register(api_client):
    response = api_client.post(
        reverse("register"), registration_payload(), format="json"
    )

    assert response.status_code == 401
    assert not User.objects.filter(username="nuevo_admin").exists()


@pytest.mark.django_db
def test_staff_cannot_register(api_client):
    staff = User.objects.create_user(
        username="staff",
        full_name="Staff",
        email="staff@example.com",
        password="ClaveSegura123!",
        is_staff=True,
    )
    api_client.force_authenticate(user=staff)

    response = api_client.post(
        reverse("register"), registration_payload(), format="json"
    )

    assert response.status_code == 403
    assert not User.objects.filter(username="nuevo_admin").exists()


@pytest.mark.django_db
def test_regular_user_cannot_register(api_client):
    user = User.objects.create_user(
        username="normal",
        full_name="Normal",
        email="normal@example.com",
        password="ClaveSegura123!",
    )
    api_client.force_authenticate(user=user)

    response = api_client.post(
        reverse("register"), registration_payload(), format="json"
    )

    assert response.status_code == 403


@pytest.mark.django_db
def test_superuser_can_register_staff_user(api_client):
    superuser = User.objects.create_superuser(
        username="root",
        full_name="Root",
        email="root@example.com",
        password="ClaveSegura123!",
    )
    api_client.force_authenticate(user=superuser)

    response = api_client.post(
        reverse("register"), registration_payload(), format="json"
    )

    assert response.status_code == 201
    user = User.objects.get(username="nuevo_admin")
    assert user.is_staff is True
    assert user.is_superuser is False
    assert "password" not in response.data
    assert "confirm_password" not in response.data


@pytest.mark.django_db
def test_superuser_cannot_escalate_privileges_through_payload(api_client):
    superuser = User.objects.create_superuser(
        username="root",
        full_name="Root",
        email="root@example.com",
        password="ClaveSegura123!",
    )
    api_client.force_authenticate(user=superuser)

    response = api_client.post(
        reverse("register"),
        registration_payload(is_staff=False, is_superuser=True),
        format="json",
    )

    assert response.status_code == 201
    user = User.objects.get(username="nuevo_admin")
    assert user.is_staff is True
    assert user.is_superuser is False


@pytest.mark.django_db
def test_superuser_gets_validation_errors_on_invalid_registration(api_client):
    superuser = User.objects.create_superuser(
        username="root",
        full_name="Root",
        email="root@example.com",
        password="ClaveSegura123!",
    )
    api_client.force_authenticate(user=superuser)

    response = api_client.post(
        reverse("register"),
        registration_payload(confirm_password="NoCoincide123!"),
        format="json",
    )

    assert response.status_code == 400
    assert "confirm_password" in response.data


@pytest.mark.django_db
def test_login_returns_jwt_tokens(api_client):
    User.objects.create_user(
        username="staff",
        full_name="Staff",
        email="staff@example.com",
        password="ClaveSegura123!",
        is_staff=True,
    )

    response = api_client.post(
        reverse("login"),
        {"username": "staff", "password": "ClaveSegura123!"},
        format="json",
    )

    assert response.status_code == 200
    assert "access" in response.data
    assert "refresh" in response.data


@pytest.mark.django_db
def test_login_rejects_invalid_credentials(api_client):
    User.objects.create_user(
        username="staff",
        full_name="Staff",
        email="staff@example.com",
        password="ClaveSegura123!",
        is_staff=True,
    )

    response = api_client.post(
        reverse("login"),
        {"username": "staff", "password": "Incorrecta"},
        format="json",
    )

    assert response.status_code == 401


@pytest.mark.django_db
def test_token_refresh_returns_new_access_token(api_client):
    User.objects.create_user(
        username="staff",
        full_name="Staff",
        email="staff@example.com",
        password="ClaveSegura123!",
        is_staff=True,
    )
    login_response = api_client.post(
        reverse("login"),
        {"username": "staff", "password": "ClaveSegura123!"},
        format="json",
    )

    response = api_client.post(
        reverse("token-refresh"),
        {"refresh": login_response.data["refresh"]},
        format="json",
    )

    assert response.status_code == 200
    assert "access" in response.data
