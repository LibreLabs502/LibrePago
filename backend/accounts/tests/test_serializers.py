import pytest

from accounts.models import User
from accounts.serializers import RegisterSerializer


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


@pytest.mark.django_db
def test_register_serializer_creates_staff_user():
    serializer = RegisterSerializer(data=registration_payload())

    assert serializer.is_valid(), serializer.errors
    user = serializer.save()

    assert user.username == "nuevo_admin"
    assert user.full_name == "Nuevo Admin"
    assert user.email == "nuevo@example.com"
    assert user.check_password("ClaveSegura123!")
    assert user.is_staff is True
    assert user.is_superuser is False
    assert "password" not in serializer.data
    assert "confirm_password" not in serializer.data


@pytest.mark.django_db
def test_register_serializer_ignores_privilege_fields_in_payload():
    serializer = RegisterSerializer(
        data=registration_payload(
            is_staff=False,
            is_superuser=True,
        )
    )

    assert serializer.is_valid(), serializer.errors
    user = serializer.save()

    assert user.is_staff is True
    assert user.is_superuser is False


@pytest.mark.django_db
def test_register_serializer_rejects_mismatched_passwords():
    serializer = RegisterSerializer(
        data=registration_payload(confirm_password="OtraClave123!")
    )

    assert not serializer.is_valid()
    assert "confirm_password" in serializer.errors
    assert not User.objects.filter(username="nuevo_admin").exists()


@pytest.mark.django_db
def test_register_serializer_rejects_weak_password():
    serializer = RegisterSerializer(
        data=registration_payload(password="123", confirm_password="123")
    )

    assert not serializer.is_valid()
    assert "password" in serializer.errors


@pytest.mark.django_db
def test_register_serializer_requires_full_name_and_email():
    serializer = RegisterSerializer(data=registration_payload(full_name="", email=""))

    assert not serializer.is_valid()
    assert "full_name" in serializer.errors
    assert "email" in serializer.errors


@pytest.mark.django_db
def test_register_serializer_rejects_duplicate_username():
    User.objects.create_user(
        username="nuevo_admin",
        full_name="Existente",
        email="existente@example.com",
        password="ClaveSegura123!",
    )

    serializer = RegisterSerializer(data=registration_payload())

    assert not serializer.is_valid()
    assert "username" in serializer.errors
