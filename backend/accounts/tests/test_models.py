import pytest
from django.core.exceptions import ValidationError

from accounts.models import User


@pytest.mark.django_db
def test_create_user():
    user = User.objects.create_user(
        username="sebas",
        full_name="sebastian rodas",
        email="asebasrr444@gmail.com",
        password="sebas12345",
    )

    assert user.pk is not None
    assert user.username == "sebas"
    assert user.full_name == "sebastian rodas"
    assert user.email == "asebasrr444@gmail.com"
    assert user.check_password("sebas12345")
    assert user.is_active is True
    assert user.is_staff is False
    assert user.is_superuser is False


@pytest.mark.django_db
def test_update_user():
    user = User.objects.create_user(
        username="sebas",
        full_name="sebastian rodas",
        email="sebas@example.com",
        password="sebas12345",
    )

    user.username = "sebas_dev"
    user.save()
    user.refresh_from_db()

    assert user.username == "sebas_dev"


@pytest.mark.django_db
def test_full_name_is_required():
    user = User(username="sin_nombre", email="sin_nombre@example.com")

    with pytest.raises(ValidationError) as exc:
        user.full_clean()

    assert "full_name" in exc.value.message_dict


@pytest.mark.django_db
def test_email_is_required():
    user = User(username="sin_email", full_name="Sin Email")

    with pytest.raises(ValidationError) as exc:
        user.full_clean()

    assert "email" in exc.value.message_dict


def test_user_does_not_have_first_or_last_name_fields():
    field_names = {field.name for field in User._meta.get_fields()}

    assert "first_name" not in field_names
    assert "last_name" not in field_names
